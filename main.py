
import argparse
from pathlib import Path
from runner import run_suite
from scenario_loader import load_scenario


def main():
    parser = argparse.ArgumentParser(
        description="CallBench - Conversational AI Evaluation Framework"
    )

    parser.add_argument(
        "--scenario",
        type=Path,
        default=Path(__file__).resolve().parent / "scenarios" / "recruitment.json",
        help="Path to a JSON scenario file"
    )

    args = parser.parse_args()

    scenario = load_scenario(args.scenario)

    ground_truth = scenario["ground_truth"]
    fields = scenario["fields"]
    test_cases = scenario["test_cases"]
    rules = scenario.get("evaluation_rules")

    report = run_suite(
        ground_truth, test_cases, fields, rules
    )

    for test_result in report["test_results"]:
        print("\nTEST:", test_result["name"])

        for field, result in test_result["field_results"].items():
            print(field, result["status"])

        print("OVERALL RESULT:", test_result["status"])

    print("\n--- CALLBENCH SUMMARY ---")
    print("Total tests:", report["total_tests"])
    print("Passed:", report["passed_tests"])
    print("Failed:", report["failed_tests"])
    print(f"Pass rate: {report['pass_rate']:.2f}%")


if __name__ == "__main__":
    main()
