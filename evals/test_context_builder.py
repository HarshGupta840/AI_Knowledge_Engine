
import json
from pathlib import Path

from enterprise_knowledge.evaluation.context_builder import (
    build_retrieval_test_case
)

from enterprise_knowledge.retrieval.vector_Search import (
    search_similar_chunks
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

GOLDEN_DATASET_PATH = (
    PROJECT_ROOT / "data" / "golden" / "retrieval_golden.json"
)


# Load the golden dataset.
with open(GOLDEN_DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

questions = (
    dataset if isinstance(dataset, list)
    else dataset["questions"]
)


# Select Q001.
golden_question = next(
    question for question in questions
    if question["id"] == "Q001"
)


# Retrieve the top 5 chunks from the baseline collection.
retrieved_points = search_similar_chunks(
    question=golden_question["question"],
    collection_name="experiment_500_100",
    top_k=5
)


# Build the DeepEval test case.
test_case = build_retrieval_test_case(
    golden_question=golden_question,
    retrieved_points=retrieved_points
)


# Display the prepared information.
print("\n========== INPUT ==========")
print(test_case.input)

print("\n========== EXPECTED EVIDENCE ==========")
print(test_case.expected_output)

print("\n========== RETRIEVED CONTEXT ==========")

for rank, context in enumerate(test_case.retrieval_context, start=1):
    print(f"\n--- Retrieved Chunk {rank} ---")
    print(context)


print("\n========== SUMMARY ==========")
print("Question ID:", golden_question["id"])
print("Retrieved chunks:", len(test_case.retrieval_context))
print("Context builder test completed.")

