from evaluator import evaluate_field
test_definition = {
    "test_name": "Salary Collection",
    "purpose": "Check whether the agent collects the correct salary",
    "persona": {
        "name": "Rahul",
        "years_of_experience": 2,
        "expected_salary_lpa": 18        
    }
}
print(test_definition["test_name"])
print(test_definition["persona"]["years_of_experience"])
print(test_definition["persona"]["expected_salary_lpa"])


ground_truth = {
    "name": "Rahul",
    "years_of_experience": 2,
    "expected_salary_lpa": 18
}

agent_output = {
    "name": "Rahul",
    "years_of_experience": 2,
    "expected_salary_lpa": 18
}


    
fields = ["name", "years_of_experience", "expected_salary_lpa"]

results = {}

for field in fields:
    result = evaluate_field(ground_truth, agent_output, field)
    results[field] = result
    print(field, result)
    
    

overall_result = "PASS"

for result in results.values():
    if result["status"] == "FAIL":
        overall_result = "FAIL"

print("OVERALL RESULT:", overall_result)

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


total_tests = len(test_cases)
passed_tests = 0
failed_tests = 0

for test in test_cases:
    print(test["name"])
    overall_result = "PASS"

    response = test["agent_output"]

    for field in fields:
        result = evaluate_field(ground_truth, response, field)
        print(field, result["status"])

        if result["status"] == "FAIL":
            overall_result = "FAIL"

    print("OVERALL RESULT:", overall_result)

    if overall_result == "PASS":
        passed_tests += 1
    else:
        failed_tests += 1

pass_rate = (passed_tests / total_tests) * 100 if total_tests else 0.0

print("\n--- CALLBENCH SUMMARY ---")
print("Total tests:", total_tests)
print("Passed:", passed_tests)
print("Failed:", failed_tests)
print(f"Pass rate: {pass_rate:.2f}%")
