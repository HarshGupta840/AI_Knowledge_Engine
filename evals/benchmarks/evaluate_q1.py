
from deepeval.models import OpenRouterModel

from deepeval.metrics import (
    ContextualPrecisionMetric,
    ContextualRecallMetric,
    ContextualRelevancyMetric
)

from enterprise_knowledge.models.config import settings

from enterprise_knowledge.retrieval.vector_Search import (
    search_similar_chunks
)

from enterprise_knowledge.evaluation.context_builder import (
    build_retrieval_test_case
)

from enterprise_knowledge.vectorStore.qdrant_client import client


QUESTION = (
    "A payment is rejected because of token validation errors. "
    "What should the Payments Team check?"
)

COLLECTION_NAME = "experiment_500_100"


def main():

    # 1. Initialize the LLM judge.
    judge = OpenRouterModel(
        model=settings.OPENROUTER_MODEL_NAME,
        api_key=settings.OPENROUTER_API_KEY
    )

    # 2. Load Q001 from the golden dataset.
    import json
    from pathlib import Path

    project_root = Path(__file__).resolve().parents[2]

    dataset_path = (
        project_root
        / "data"
        / "golden"
        / "retrieval_golden.json"
    )

    with open(dataset_path, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    questions = (
        dataset if isinstance(dataset, list)
        else dataset["questions"]
    )

    golden_question = next(
        question for question in questions
        if question["id"] == "Q001"
    )

    # 3. Retrieve the top 5 chunks.
    retrieved_points = search_similar_chunks(
        question=QUESTION,
        collection_name=COLLECTION_NAME,
        top_k=5
    )

    # 4. Prepare the DeepEval test case.
    test_case = build_retrieval_test_case(
        golden_question=golden_question,
        retrieved_points=retrieved_points
    )

    # 5. Initialize the three evaluation metrics.
    metrics = [
        ContextualPrecisionMetric(
            threshold=0.7,
            model=judge,
            include_reason=True
        ),

        ContextualRecallMetric(
            threshold=0.7,
            model=judge,
            include_reason=True
        ),

        ContextualRelevancyMetric(
            threshold=0.7,
            model=judge,
            include_reason=True
        )
    ]

    # 6. Evaluate the test case.
    print("\nStarting Q001 evaluation...")

    for metric in metrics:

        print("\n" + "=" * 60)
        print(f"METRIC: {metric.__class__.__name__}")
        print("=" * 60)

        metric.measure(test_case)

        print(f"Score: {metric.score}")
        print(f"Success: {metric.is_successful()}")

        print(f"Reason: {metric.reason}")

    print("\nQ001 evaluation completed.")


if __name__ == "__main__":
    try:
        main()
    finally:
        client.close()
