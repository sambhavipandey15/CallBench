
from evaluator import evaluate_field


def run_test(ground_truth, test, fields):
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