
from evaluator import evaluate_field


def validate_config(ground_truth, fields):
    if not isinstance(ground_truth, dict):
        raise ValueError("Ground truth must be a dictionary")

    if not isinstance(fields, list) or not fields:
        raise ValueError("Fields must be a non-empty list")

    for field in fields:
        if not isinstance(field, str) or not field.strip():
            raise ValueError("Field names must be non-empty strings")

        if field not in ground_truth:
            raise ValueError(
                f"Field '{field}' is missing from ground truth"
            )

    if len(fields) != len(set(fields)):
        raise ValueError("Duplicate fields are not allowed")


def validate_test_case(test):
    if not isinstance(test, dict):
        raise ValueError("Test case must be a dictionary")

    if "name" not in test:
        raise ValueError("Test case is missing a name")

    if not isinstance(test["name"], str) or not test["name"].strip():
        raise ValueError("Test name must be a non-empty string")

    if "agent_output" not in test:
        raise ValueError("Test case is missing agent_output")

    if not isinstance(test["agent_output"], dict):
        raise ValueError("Agent output must be a dictionary")


def run_test(ground_truth, test, fields):
    validate_config(ground_truth, fields)
    validate_test_case(test)

    overall_result = "PASS"
    field_results = {}

    response = test["agent_output"]

    for field in fields:
        result = evaluate_field(ground_truth, response, field)
        field_results[field] = result

        if result["status"] == "FAIL":
            overall_result = "FAIL"

    return {
        "name": test["name"],
        "status": overall_result,
        "field_results": field_results
    }


def run_suite(ground_truth, test_cases, fields):
    validate_config(ground_truth, fields)

    if not isinstance(test_cases, list):
        raise ValueError("Test cases must be a list")

    test_results = []
    passed_tests = 0
    failed_tests = 0

    for test in test_cases:
        result = run_test(ground_truth, test, fields)
        test_results.append(result)

        if result["status"] == "PASS":
            passed_tests += 1
        else:
            failed_tests += 1

    total_tests = len(test_cases)

    pass_rate = (
        passed_tests / total_tests * 100
        if total_tests else 0.0
    )

    return {
        "total_tests": total_tests,
        "passed_tests": passed_tests,
        "failed_tests": failed_tests,
        "pass_rate": pass_rate,
        "test_results": test_results
    }
