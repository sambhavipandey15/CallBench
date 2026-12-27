from runner import run_suite


ground_truth = {
    "name": "Rahul",
    "years_of_experience": 2,
    "expected_salary_lpa": 18
}

fields = [
    "name",
    "years_of_experience",
    "expected_salary_lpa"
]

test_cases = [
    {
        "name": "Perfect Response",
        "agent_output": {
            "name": "Rahul",
            "years_of_experience": 2,
            "expected_salary_lpa": 18
        }
    },
    {
        "name": "Wrong Salary",
        "agent_output": {
            "name": "Rahul",
            "years_of_experience": 2,
            "expected_salary_lpa": 25
        }
    },
    {
        "name": "Missing Salary",
        "agent_output": {
            "name": "Rahul",
            "years_of_experience": 2
        }
    },
    {
        "name": "Empty Salary",
        "agent_output": {
            "name": "Rahul",
            "years_of_experience": 2,
            "expected_salary_lpa": None
        }
    },
    {
        "name": "Wrong Name",
        "agent_output": {
            "name": "Simran",
            "years_of_experience": 2,
            "expected_salary_lpa": 18
        }
    }
]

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