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
    }
]

for test in test_cases:
    print(test["name"])