from enterprise_knowledge.database.connection import engine
from sqlalchemy import text
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

BENCHMARK_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "benchmark_evidence.json"
)

DOCUMENTS_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "markdown"
)
def get_available_document_ids():
    query = text("""
        SELECT document_id
        FROM documents
    """)

    with engine.connect() as connection:
        result = connection.execute(query)

        return {
            row.document_id
            for row in result
        }

def load_benchmark():
    with open(BENCHMARK_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def validate_benchmark():
    questions = load_benchmark()

    errors = []
    warnings = []

    # 1. Check total questions
    if len(questions) != 30:
        errors.append(
            f"Expected 30 questions, found {len(questions)}."
        )

    question_ids = set()
    evidence_ids = set()

    answerable_count = 0
    unanswerable_count = 0
    total_evidence = 0

    available_document_ids=get_available_document_ids()

    # 2. Validate every question
    for question in questions:
        question_id = question.get("id")
        question_text = question.get("question")
        answerability = question.get("answerability")
        evidence = question.get("evidence")

        if not question_id:
            errors.append("A question is missing its ID.")
            continue

        if question_id in question_ids:
            errors.append(f"Duplicate question ID: {question_id}")

        question_ids.add(question_id)

        if not question_text:
            errors.append(f"{question_id}: Missing question text.")

        if answerability not in ("answerable", "unanswerable"):
            errors.append(
                f"{question_id}: Invalid answerability value."
            )
            continue

        if not isinstance(evidence, list):
            errors.append(
                f"{question_id}: Evidence must be a list."
            )
            continue

        if answerability == "answerable":
            answerable_count += 1

            if not evidence:
                errors.append(
                    f"{question_id}: Answerable question has no evidence."
                )

        else:
            unanswerable_count += 1

            if evidence:
                errors.append(
                    f"{question_id}: Unanswerable question has evidence."
                )

        # 3. Validate individual evidence statements
        for item in evidence:
            total_evidence += 1

            evidence_id = item.get("evidence_id")
            source_document_id = item.get("source_document_id")
            statement = item.get("statement")

            if not evidence_id:
                errors.append(
                    f"{question_id}: Evidence is missing its ID."
                )
                continue

            if evidence_id in evidence_ids:
                errors.append(
                    f"Duplicate evidence ID: {evidence_id}"
                )

            evidence_ids.add(evidence_id)

            if not source_document_id:
                errors.append(
                    f"{evidence_id}: Missing source document ID."
                )
            elif source_document_id not in available_document_ids:
                errors.append(
                    f"{evidence_id}: Unknown source document "
                    f"{source_document_id}."
                )

            if not statement or not statement.strip():
                errors.append(
                    f"{evidence_id}: Missing evidence statement."
                )

    # 4. Check expected question IDs
    expected_ids = {
        f"Q{i:03d}" for i in range(1, 31)
    }

    missing_ids = expected_ids - question_ids
    unexpected_ids = question_ids - expected_ids

    if missing_ids:
        errors.append(
            f"Missing question IDs: {sorted(missing_ids)}"
        )

    if unexpected_ids:
        warnings.append(
            f"Unexpected question IDs: {sorted(unexpected_ids)}"
        )

    # 5. Print report
    print("\n" + "=" * 65)
    print("BENCHMARK VALIDATION REPORT")
    print("=" * 65)

    print("Total questions:", len(questions))
    print("Answerable questions:", answerable_count)
    print("Unanswerable questions:", unanswerable_count)
    print("Total evidence statements:", total_evidence)
    print("Unique evidence IDs:", len(evidence_ids))
    print("Available source documents:", len(available_document_ids))

    print("\nERRORS:", len(errors))
    for error in errors:
        print(" -", error)

    print("\nWARNINGS:", len(warnings))
    for warning in warnings:
        print(" -", warning)

    if not errors:
        print("\nBENCHMARK STRUCTURE VALIDATION PASSED.")
    else:
        print("\nBENCHMARK STRUCTURE VALIDATION FAILED.")


if __name__ == "__main__":
    validate_benchmark()
