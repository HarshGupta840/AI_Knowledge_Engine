# The runner will:
# 1. Load the golden dataset.
# 2. Convert each record's evidence into context.
# 3. Generate an answer using RAGGenerator.
# 4. Create a DeepEval LLMTestCase.
# 5. Evaluate the test cases.
# 6. Save the results.


import json
from pathlib import Path

from deepeval import evaluate
from deepeval.test_case import LLMTestCase

from enterprise_knowledge.llm.llm_client import LLMClient
from enterprise_knowledge.rag.generation import RAGGenerator

from evals.generation.generation_metrics import (
    OpenRouterDeepEvalModel,
    get_generation_metrics,
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

GOLDEN_DATASET_PATH = (
    PROJECT_ROOT / "data" / "golden" / "retrieval_golden.json"
)

RESULTS_DIR = Path(__file__).resolve().parent / "results"

RESULTS_PATH = RESULTS_DIR / "generation_results.json"


def load_golden_dataset() -> list[dict]:
    """Load the generation evaluation dataset."""

    with open(GOLDEN_DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def build_generation_context(record: dict) -> dict:
    """
    Convert golden evidence into the context format
    expected by RAGGenerator.
    """

    evidence = record.get("evidence", [])

    if evidence:
        context_parts = []

        for index, item in enumerate(evidence, start=1):
            context_parts.append(
                f"""
[Source {index}]
Document ID: {item['source_document_id']}

Content:
{item['statement']}
""".strip()
            )

        context = "\n\n".join(context_parts)

    else:
        context = "No relevant evidence was retrieved."

    return {
        "question": record["question"],
        "context": context,
    }


def save_results(results: list[dict]) -> None:
    """Save generation evaluation results."""

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    temporary_path = RESULTS_PATH.with_suffix(".tmp")

    with open(temporary_path, "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False,
        )

    temporary_path.replace(RESULTS_PATH)


def main():

    golden_dataset = load_golden_dataset()

    generator = RAGGenerator(LLMClient())

    evaluation_model = OpenRouterDeepEvalModel()

    metrics = get_generation_metrics(evaluation_model)

    test_cases = []
    generation_results = []

    for record in golden_dataset:
        if record["answerability"] != "answerable":
            continue

        print(f"Generating answer for {record['id']}...")

        context_data = build_generation_context(record)

        generated_answer = generator.generate(context_data)

        retrieval_context = [
            item["statement"]
            for item in record.get("evidence", [])
        ]

        test_case = LLMTestCase(
            input=record["question"],
            actual_output=generated_answer,
            retrieval_context=retrieval_context,
        )

        test_cases.append(test_case)

        generation_results.append(
            {
                "question_id": record["id"],
                "question": record["question"],
                "answerability": record["answerability"],
                "category": record["category"],
                "generated_answer": generated_answer,
            }
        )

    print("\nStarting DeepEval generation evaluation...")

    evaluation_results = evaluate(
        test_cases=test_cases,
        metrics=metrics,
    )

    save_results(generation_results)

    print("\nGeneration evaluation completed.")
    print(f"Results saved to: {RESULTS_PATH}")


if __name__ == "__main__":
    main()
