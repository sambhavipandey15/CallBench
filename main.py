from pathlib import Path
from runner import run_suite
from scenario_loader import load_scenario


scenario_path = Path(__file__).resolve().parent / "scenarios" / "recruitment.json"

scenario = load_scenario(scenario_path)

ground_truth = scenario["ground_truth"]
fields = scenario["fields"]
test_cases = scenario["test_cases"]

report = run_suite(ground_truth, test_cases, fields)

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