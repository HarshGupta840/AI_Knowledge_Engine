
import json
from pathlib import Path
from collections import defaultdict
from statistics import mean


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RESULTS_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "full_benchmark_results.json"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "benchmark_analysis_report.json"
)


METRICS = [
    "ContextualPrecisionMetric",
    "ContextualRecallMetric"
]


def load_results():

    if not RESULTS_PATH.exists():
        raise FileNotFoundError(
            f"Benchmark results not found: {RESULTS_PATH}"
        )

    with open(RESULTS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def configuration_label(result):

    return (
        f"{result['chunk_size']}/"
        f"{result['chunk_overlap']}"
    )


def calculate_average(records):

    scores = [
        record["score"]
        for record in records
        if record.get("status") == "success"
        and isinstance(record.get("score"), (int, float))
    ]

    if not scores:
        return None

    return round(mean(scores), 4)


def aggregate_overall(results):

    grouped = defaultdict(list)

    for result in results:

        if result.get("status") != "success":
            continue

        key = (
            configuration_label(result),
            result["metric"]
        )

        grouped[key].append(result)

    summary = {}

    configurations = sorted(
        {
            configuration_label(result)
            for result in results
            if "chunk_size" in result
        }
    )

    for configuration in configurations:

        summary[configuration] = {}

        for metric in METRICS:

            records = grouped[(configuration, metric)]

            summary[configuration][metric] = {
                "average_score": calculate_average(records),
                "successful_questions": len(records)
            }

    return summary


def aggregate_by_category(results):

    grouped = defaultdict(list)

    for result in results:

        if result.get("status") != "success":
            continue

        key = (
            configuration_label(result),
            result.get("category", "unknown"),
            result["metric"]
        )

        grouped[key].append(result)

    summary = {}

    categories = sorted(
        {
            result.get("category", "unknown")
            for result in results
        }
    )

    configurations = sorted(
        {
            configuration_label(result)
            for result in results
            if "chunk_size" in result
        }
    )

    for configuration in configurations:

        summary[configuration] = {}

        for category in categories:

            summary[configuration][category] = {}

            for metric in METRICS:

                records = grouped[
                    (configuration, category, metric)
                ]

                summary[configuration][category][metric] = {
                    "average_score": calculate_average(records),
                    "successful_questions": len(records)
                }

    return summary


def aggregate_by_question(results):

    grouped = defaultdict(list)

    for result in results:

        if result.get("status") != "success":
            continue

        key = (
            result["question_id"],
            configuration_label(result),
            result["metric"]
        )

        grouped[key].append(result)

    summary = {}

    for (question_id, configuration, metric), records in grouped.items():

        summary.setdefault(question_id, {})
        summary[question_id].setdefault(configuration, {})

        summary[question_id][configuration][metric] = (
            calculate_average(records)
        )

    return summary


def find_best_configurations(category_summary):

    best_results = {}

    for configuration, categories in category_summary.items():

        for category, metrics in categories.items():

            for metric, details in metrics.items():

                score = details["average_score"]

                if score is None:
                    continue

                best_results.setdefault(category, {})
                current_best = best_results[category].get(metric)

                if (
                    current_best is None
                    or score > current_best["average_score"]
                ):

                    best_results[category][metric] = {
                        "configuration": configuration,
                        "average_score": score
                    }

    return best_results


def calculate_failure_summary(results):

    failures = [
        result
        for result in results
        if result.get("status") == "failed"
    ]

    return {
        "total_records": len(results),
        "successful_evaluations": sum(
            1 for result in results
            if result.get("status") == "success"
        ),
        "failed_evaluations": len(failures),
        "failure_details": [
            {
                "question_id": result.get("question_id"),
                "configuration": (
                    configuration_label(result)
                    if "chunk_size" in result else None
                ),
                "metric": result.get("metric"),
                "error": result.get("error")
            }
            for result in failures
        ]
    }


def print_overall_summary(summary):

    print("\n" + "=" * 85)
    print("OVERALL CONFIGURATION COMPARISON")
    print("=" * 85)

    print(
        f"{'Configuration':<18}"
        f"{'Precision':<20}"
        f"{'Recall':<20}"
    )

    print("-" * 85)

    for configuration, metrics in summary.items():

        precision = metrics[
            "ContextualPrecisionMetric"
        ]["average_score"]

        recall = metrics[
            "ContextualRecallMetric"
        ]["average_score"]

        precision_text = (
            f"{precision:.4f}" if precision is not None else "N/A"
        )

        recall_text = (
            f"{recall:.4f}" if recall is not None else "N/A"
        )

        print(
            f"{configuration:<18}"
            f"{precision_text:<20}"
            f"{recall_text:<20}"
        )


def print_category_summary(summary):

    print("\n" + "=" * 85)
    print("CATEGORY-WISE COMPARISON")
    print("=" * 85)

    for configuration, categories in summary.items():

        print(f"\nConfiguration: {configuration}")

        for category, metrics in categories.items():

            precision = metrics[
                "ContextualPrecisionMetric"
            ]["average_score"]

            recall = metrics[
                "ContextualRecallMetric"
            ]["average_score"]

            precision_text = (
                f"{precision:.4f}" if precision is not None else "N/A"
            )

            recall_text = (
                f"{recall:.4f}" if recall is not None else "N/A"
            )

            print(
                f"  {category:<20} "
                f"Precision: {precision_text:<10} "
                f"Recall: {recall_text}"
            )


def print_best_configurations(best_results):

    print("\n" + "=" * 85)
    print("BEST CONFIGURATION BY CATEGORY")
    print("=" * 85)

    for category, metrics in best_results.items():

        print(f"\nCategory: {category}")

        for metric, details in metrics.items():

            print(
                f"  {metric}: "
                f"{details['configuration']} "
                f"(score: {details['average_score']:.4f})"
            )


def main():

    results = load_results()

    print("Loaded benchmark records:", len(results))

    overall_summary = aggregate_overall(results)

    category_summary = aggregate_by_category(results)

    question_summary = aggregate_by_question(results)

    best_configurations = find_best_configurations(
        category_summary
    )

    failure_summary = calculate_failure_summary(results)

    report = {
        "overall_comparison": overall_summary,
        "category_comparison": category_summary,
        "question_comparison": question_summary,
        "best_configurations_by_category": best_configurations,
        "execution_summary": failure_summary
    }

    with open(REPORT_PATH, "w", encoding="utf-8") as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print_overall_summary(overall_summary)

    print_category_summary(category_summary)

    print_best_configurations(best_configurations)

    print("\n" + "=" * 85)
    print("EXECUTION SUMMARY")
    print("=" * 85)

    print(
        "Successful evaluations:",
        failure_summary["successful_evaluations"]
    )

    print(
        "Failed evaluations:",
        failure_summary["failed_evaluations"]
    )

    print("\nReport saved to:")
    print(REPORT_PATH)


if __name__ == "__main__":
    main()
