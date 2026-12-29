
import json
from pathlib import Path
from collections import Counter, defaultdict


PROJECT_ROOT = Path(__file__).resolve().parents[2]

RESULTS_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "full_benchmark_results.json"
)


with open(RESULTS_PATH, "r", encoding="utf-8") as file:
    results = json.load(file)


failures = [
    result
    for result in results
    if result.get("status") == "failed"
]


print("\nTOTAL FAILED EVALUATIONS:", len(failures))


# Count failures by configuration.
configuration_failures = Counter(
    (
        result["chunk_size"],
        result["chunk_overlap"]
    )
    for result in failures
)


print("\nFAILURES BY CONFIGURATION")

for configuration, count in sorted(configuration_failures.items()):
    print(f"{configuration[0]}/{configuration[1]}: {count}")


# Count failures by metric.
metric_failures = Counter(
    result.get("metric", "Unknown")
    for result in failures
)


print("\nFAILURES BY METRIC")

for metric, count in metric_failures.items():
    print(f"{metric}: {count}")


# Count failures by error message.
error_groups = defaultdict(list)

for result in failures:

    error = result.get("error", "Unknown error")

    error_groups[error].append(result)


print("\nERROR GROUPS")

for error, records in error_groups.items():

    print("\n" + "-" * 70)
    print("ERROR:", error)
    print("OCCURRENCES:", len(records))

    for record in records:
        print(
            f"Question: {record.get('question_id')} | "
            f"Configuration: "
            f"{record.get('chunk_size')}/"
            f"{record.get('chunk_overlap')} | "
            f"Metric: {record.get('metric')}"
        )
