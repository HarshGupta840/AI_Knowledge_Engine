
import json
import os
import time

from pathlib import Path

from dotenv import load_dotenv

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


load_dotenv()

os.environ[
    "DEEPEVAL_PER_ATTEMPT_TIMEOUT_SECONDS_OVERRIDE"
] = "180"


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "benchmark_evidence.json"
)

RESULTS_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "quick_benchmark_results.json"
)


CONFIGURATIONS = [
    (500, 100),
    (256, 30)
]


# Five representative questions from different categories.
SELECTED_QUESTION_IDS = [
    "Q001",
    "Q007",
    "Q014",
    "Q023",
    "Q024"
]


TOP_K = 5


def load_dataset():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    questions = (
        dataset if isinstance(dataset, list)
        else dataset["questions"]
    )

    return [
        question
        for question in questions
        if question["id"] in SELECTED_QUESTION_IDS
        and question["answerability"] == "answerable"
    ]


def create_metrics(judge):

    return [
        ContextualPrecisionMetric(
            threshold=0.7,
            model=judge,
            include_reason=True
        ),

        ContextualRecallMetric(
            threshold=0.7,
            model=judge,
            include_reason=True
        )
    ]


def run_benchmark():

    questions = load_dataset()

    judge = OpenRouterModel(
        model=settings.OPENROUTER_MODEL_NAME,
        api_key=settings.OPENROUTER_API_KEY
    )

    all_results = []

    total_start = time.time()

    for chunk_size, chunk_overlap in CONFIGURATIONS:

        collection_name = (
            f"experiment_{chunk_size}_{chunk_overlap}"
        )

        print("\n" + "=" * 70)
        print(f"CONFIGURATION: {chunk_size}/{chunk_overlap}")
        print("=" * 70)

        for question in questions:

            question_id = question["id"]

            print(f"\nEvaluating {question_id}...")

            question_start = time.time()

            try:

                # Retrieve once per question/configuration.
                retrieved_points = search_similar_chunks(
                    question=question["question"],
                    collection_name=collection_name,
                    top_k=TOP_K
                )

                test_case = build_retrieval_test_case(
                    golden_question=question,
                    retrieved_points=retrieved_points
                )

                metric_results = {}

                for metric in create_metrics(judge):

                    metric_name = metric.__class__.__name__

                    metric.measure(test_case)

                    metric_results[metric_name] = {
                        "score": metric.score,
                        "success": metric.is_successful(),
                        "reason": metric.reason
                    }

                    print(
                        f"{metric_name}: "
                        f"{metric.score:.4f}"
                    )

                all_results.append({
                    "question_id": question_id,
                    "category": question["category"],
                    "chunk_size": chunk_size,
                    "chunk_overlap": chunk_overlap,
                    "collection_name": collection_name,
                    "retrieved_chunk_ids": [
                        (point.payload or {}).get("chunk_id")
                        for point in retrieved_points
                    ],
                    "metrics": metric_results,
                    "execution_time_seconds": round(
                        time.time() - question_start, 2
                    ),
                    "status": "success"
                })

            except Exception as error:

                print(
                    f"Evaluation failed for {question_id}: {error}"
                )

                all_results.append({
                    "question_id": question_id,
                    "chunk_size": chunk_size,
                    "chunk_overlap": chunk_overlap,
                    "collection_name": collection_name,
                    "status": "failed",
                    "error": str(error)
                })

            # Save results after every question.
            with open(
                RESULTS_PATH,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    all_results,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

    print("\n" + "=" * 70)
    print("QUICK BENCHMARK COMPLETED")
    print("=" * 70)

    print("Total evaluations:", len(all_results))
    print(
        "Total execution time:",
        round(time.time() - total_start, 2),
        "seconds"
    )

    print("Results saved to:", RESULTS_PATH)


if __name__ == "__main__":

    try:
        run_benchmark()

    finally:
        client.close()
