import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "golden"
    / "retrieval_golden.json"
)

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

print("Top-level type:", type(dataset).__name__)

if isinstance(dataset, list):
    print("Total questions:", len(dataset))
    question = next(
        (item for item in dataset if item.get("id") == "Q001"),
        None
    )
elif isinstance(dataset, dict):
    print("Top-level keys:", list(dataset.keys()))

    questions = dataset.get("questions", [])
    print("Total questions:", len(questions))

    question = next(
        (item for item in questions if item.get("id") == "Q001"),
        None
    )
else:
    question = None

print("\nQ001:")
print(json.dumps(question, indent=4, ensure_ascii=False))