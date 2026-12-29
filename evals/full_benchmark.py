
import json
import os
import time

from pathlib import Path
from dotenv import load_dotenv

# --------------------------------------------------
# 1. Environment configuration
# --------------------------------------------------

load_dotenv()

os.environ["DEEPEVAL_PER_ATTEMPT_TIMEOUT_SECONDS_OVERRIDE"] = "180"


# --------------------------------------------------
# 2. Imports
# --------------------------------------------------

from deepeval.models import OpenRouterModel

from deepeval.metrics import (
    ContextualPrecisionMetric,
    ContextualRecallMetric
)

from enterprise_knowledge.models.config import settings

from enterprise_knowledge.retrieval.vector_Search import (
    search_similar_chunks
)

from enterprise_knowledge.evaluation.context_builder import (
    build_retrieval_test_case
)

from enterprise_knowledge.vectorStore.qdrant_client import client


# --------------------------------------------------
# 3. Project configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "golden"
    / "retrieval_golden.json"
)

RESULTS_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "full_benchmark_results.json"
)

CONFIGURATIONS = [
    (500, 100),
    (256, 30),
    (512, 50),
    (512, 100),
    (768, 100),
    (1024, 150)
]

TOP_K = 5

METRIC_NAMES = [
    "ContextualPrecisionMetric",
    "ContextualRecallMetric"
]


# --------------------------------------------------
# 4. Dataset handling
# --------------------------------------------------

def load_dataset():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    questions = (
        dataset if isinstance(dataset, list)
        else dataset["questions"]
    )

    answerable_questions = [
        question
        for question in questions
        if question["answerability"] == "answerable"
    ]

    return answerable_questions


# --------------------------------------------------
# 5. Result file handling
# --------------------------------------------------

def load_existing_results():

    if not RESULTS_PATH.exists():
        return []

    with open(RESULTS_PATH, "r", encoding="utf-8") as file:
        results = json.load(file)

    if not isinstance(results, list):
        raise ValueError("Benchmark results must be a JSON list.")

    return results


def save_results(results):

    RESULTS_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary_path = RESULTS_PATH.with_suffix(".tmp")

    with open(temporary_path, "w", encoding="utf-8") as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Replace the previous file only after writing succeeds.
    temporary_path.replace(RESULTS_PATH)


# --------------------------------------------------
# 6. Evaluation identity and resume logic
# --------------------------------------------------

def get_evaluation_key(
    result
):

    return (
        result.get("question_id"),
        result.get("chunk_size"),
        result.get("chunk_overlap"),
        result.get("metric")
    )


def evaluation_already_completed(
    results,
    question_id,
    chunk_size,
    chunk_overlap,
    metric_name
):

    expected_key = (
        question_id,
        chunk_size,
        chunk_overlap,
        metric_name
    )

    return any(
        get_evaluation_key(result) == expected_key
        and result.get("status") == "success"
        for result in results
    )


def save_evaluation_result(
    results,
    new_result
):

    """
    Keep only the latest record for this exact evaluation.

    A previous failed record is replaced when retried.
    Successful records are not overwritten because
    completed evaluations are skipped.
    """

    new_key = get_evaluation_key(new_result)

    results[:] = [
        result
        for result in results
        if get_evaluation_key(result) != new_key
    ]

    results.append(new_result)

    save_results(results)


# --------------------------------------------------
# 7. DeepEval metric creation
# --------------------------------------------------

def create_metric(
    metric_name,
    judge
):

    if metric_name == "ContextualPrecisionMetric":

        return ContextualPrecisionMetric(
            threshold=0.7,
            model=judge,
            include_reason=True
        )

    if metric_name == "ContextualRecallMetric":

        return ContextualRecallMetric(
            threshold=0.7,
            model=judge,
            include_reason=True
        )

    raise ValueError(
        f"Unknown metric: {metric_name}"
    )


# --------------------------------------------------
# 8. Benchmark execution
# --------------------------------------------------

def run_benchmark():

    questions = load_dataset()

    results = load_existing_results()

    judge = OpenRouterModel(
        model=settings.OPENROUTER_MODEL_NAME,
        api_key=settings.OPENROUTER_API_KEY
    )

    total_start = time.time()

    total_expected = (
        len(questions)
        * len(CONFIGURATIONS)
        * len(METRIC_NAMES)
    )

    print("\n" + "=" * 70)
    print("ENTERPRISE RAG RETRIEVAL BENCHMARK")
    print("=" * 70)

    print("Answerable questions:", len(questions))
    print("Configurations:", len(CONFIGURATIONS))
    print("Metrics:", len(METRIC_NAMES))
    print("Expected evaluations:", total_expected)
    print("Existing result records:", len(results))

    for chunk_size, chunk_overlap in CONFIGURATIONS:

        collection_name = (
            f"experiment_{chunk_size}_{chunk_overlap}"
        )

        print("\n" + "=" * 70)
        print(f"CONFIGURATION: {chunk_size}/{chunk_overlap}")
        print("=" * 70)

        if not client.collection_exists(collection_name):

            raise ValueError(
                f"Missing Qdrant collection: {collection_name}"
            )

        for question in questions:

            question_id = question["id"]

            # Identify only evaluations without successful results.
            pending_metrics = [
                metric_name
                for metric_name in METRIC_NAMES
                if not evaluation_already_completed(
                    results,
                    question_id,
                    chunk_size,
                    chunk_overlap,
                    metric_name
                )
            ]

            if not pending_metrics:

                print(
                    f"\nSkipping {question_id}: "
                    "all metrics already completed."
                )

                continue

            print("\nQuestion:", question_id)
            print("Category:", question["category"])
            print("Pending metrics:", pending_metrics)

            # ------------------------------------------
            # 8A. Retrieve chunks only once
            # ------------------------------------------

            try:

                retrieved_points = search_similar_chunks(
                    question=question["question"],
                    collection_name=collection_name,
                    top_k=TOP_K
                )

                test_case = build_retrieval_test_case(
                    golden_question=question,
                    retrieved_points=retrieved_points
                )

            except Exception as error:

                print("Retrieval failed:", error)

                for metric_name in pending_metrics:

                    failure_result = {
                        "question_id": question_id,
                        "category": question["category"],
                        "chunk_size": chunk_size,
                        "chunk_overlap": chunk_overlap,
                        "collection_name": collection_name,
                        "metric": metric_name,
                        "status": "failed",
                        "error": str(error)
                    }

                    save_evaluation_result(
                        results,
                        failure_result
                    )

                continue

            # ------------------------------------------
            # 8B. Run pending metrics
            # ------------------------------------------

            for metric_name in pending_metrics:

                print("\nRunning:", metric_name)

                metric_start = time.time()

                try:

                    metric = create_metric(
                        metric_name,
                        judge
                    )

                    metric.measure(test_case)

                    metric_result = {
                        "question_id": question_id,
                        "category": question["category"],
                        "chunk_size": chunk_size,
                        "chunk_overlap": chunk_overlap,
                        "collection_name": collection_name,
                        "metric": metric_name,

                        # LLM judge score.
                        "score": metric.score,

                        # Whether the score passed threshold.
                        "threshold_passed": metric.is_successful(),

                        "reason": metric.reason,

                        "retrieved_chunk_ids": [
                            (point.payload or {}).get("chunk_id")
                            for point in retrieved_points
                        ],

                        "execution_time_seconds": round(
                            time.time() - metric_start,
                            2
                        ),

                        # API evaluation completed successfully.
                        "status": "success"
                    }

                    print(
                        f"Score: {metric.score:.4f}"
                    )

                    print(
                        "Threshold passed:",
                        metric.is_successful()
                    )

                except Exception as error:

                    print("Metric failed:", error)

                    metric_result = {
                        "question_id": question_id,
                        "category": question["category"],
                        "chunk_size": chunk_size,
                        "chunk_overlap": chunk_overlap,
                        "collection_name": collection_name,
                        "metric": metric_name,
                        "status": "failed",
                        "error": str(error)
                    }

                # --------------------------------------
                # 8C. Save after every metric
                # --------------------------------------

                save_evaluation_result(
                    results,
                    metric_result
                )

    # --------------------------------------------------
    # 9. Final benchmark summary
    # --------------------------------------------------

    # Count unique evaluation combinations.
    unique_results = {
        get_evaluation_key(result): result
        for result in results
    }

    successful = sum(
        1
        for result in unique_results.values()
        if result.get("status") == "success"
    )

    failed = sum(
        1
        for result in unique_results.values()
        if result.get("status") == "failed"
    )

    pending = max(
        total_expected - len(unique_results),
        0
    )

    print("\n" + "=" * 70)
    print("FULL BENCHMARK FINISHED")
    print("=" * 70)

    print("Expected evaluations:", total_expected)
    print("Successful evaluations:", successful)
    print("Failed evaluations:", failed)
    print("Pending evaluations:", pending)

    print(
        "Total execution time:",
        round(time.time() - total_start, 2),
        "seconds"
    )

    print("Results saved at:", RESULTS_PATH)


# --------------------------------------------------
# 10. Application entry point
# --------------------------------------------------

if __name__ == "__main__":

    try:

        run_benchmark()

    finally:

        client.close()
