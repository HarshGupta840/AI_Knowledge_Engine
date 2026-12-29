
import json
from pathlib import Path

from enterprise_knowledge.models.config import settings
from enterprise_knowledge.retrieval.vector_Search import search_similar_chunks


PROJECT_ROOT = Path(__file__).resolve().parents[2]

EVALUATION_DATASET = (
    PROJECT_ROOT / "data" / "evaluation" / "test_case.json"
)


def load_test_cases():
    """Load manually annotated retrieval test cases."""

    with open(EVALUATION_DATASET, "r", encoding="utf-8") as file:
        return json.load(file)


def evaluate_single_query(
    relevant_chunk_ids: list[str],
    retrieved_chunk_ids: list[str],
    k: int
) -> dict:
    """Calculate retrieval metrics for one query."""

    relevant = set(relevant_chunk_ids)
    retrieved = retrieved_chunk_ids[:k]

    relevant_retrieved = [
        chunk_id for chunk_id in retrieved
        if chunk_id in relevant
    ]

    precision = len(relevant_retrieved) / k

    recall = (
        len(relevant_retrieved) / len(relevant)
        if relevant else 0.0
    )

    reciprocal_rank = 0.0

    for rank, chunk_id in enumerate(retrieved, start=1):
        if chunk_id in relevant:
            reciprocal_rank = 1 / rank
            break

    hit_rate = 1.0 if relevant_retrieved else 0.0

    return {
        "precision": precision,
        "recall": recall,
        "mrr": reciprocal_rank,
        "hit_rate": hit_rate
    }


over_all_precision=[]
over_all_recall=[]
over_all_mrr=[]
over_all_hitrate=[]
def evaluate_retrieval():
    """Evaluate the existing dense retrieval system."""

    test_cases = load_test_cases()
    k = settings.TOP_K

    total_metrics = {
        "precision": 0.0,
        "recall": 0.0,
        "mrr": 0.0,
        "hit_rate": 0.0
    }

    print("\n" + "=" * 80)
    print("RETRIEVAL EVALUATION")
    print("TOP_K:", k)
    print("TOTAL TEST QUESTIONS:", len(test_cases))
    print("=" * 80)

    for test_case in test_cases:

        question = test_case["question"]
        relevant_chunk_ids = test_case["relevant_chunk_ids"]

        search_results = search_similar_chunks(question)

        retrieved_chunk_ids = [
            point.payload.get("chunk_id")
            for point in search_results
            if point.payload and point.payload.get("chunk_id")
        ]

        metrics = evaluate_single_query(
            relevant_chunk_ids=relevant_chunk_ids,
            retrieved_chunk_ids=retrieved_chunk_ids,
            k=k
        )

        for metric_name, metric_value in metrics.items():
            total_metrics[metric_name] += metric_value

        print("\n" + "-" * 80)
        print("QUESTION ID:", test_case["id"])
        print("QUESTION:", question)

        print("\nEXPECTED CHUNKS:")
        print(relevant_chunk_ids)

        print("\nRETRIEVED CHUNKS:")
        print(retrieved_chunk_ids)

        print("\nMETRICS:")
        for metric_name, metric_value in metrics.items():
            print(f"{metric_name.upper()}@{k}: {metric_value:.4f}")

    # Calculate average metrics across all test questions.
    number_of_questions = len(test_cases)

    if number_of_questions == 0:
        print("\nNo test questions found.")
        return

    print("\n" + "=" * 80)
    print("FINAL RETRIEVAL EVALUATION RESULTS")
    print("=" * 80)

    for metric_name, total_value in total_metrics.items():
        average = total_value / number_of_questions
        print(f"{metric_name.upper()}@{k}: {average:.4f}")

    print("=" * 80)


if __name__ == "__main__":
    evaluate_retrieval()
