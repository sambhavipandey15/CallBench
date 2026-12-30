from comparators import compare_values


def evaluate_field(ground_truth, agent_output, field, rule=None):
    expected = ground_truth[field]

    if field not in agent_output:
        return {
            "status": "FAIL",
            "expected": expected,
            "actual": None,
            "reason": "Required field was not collected"
        }

    actual = agent_output[field]

    if actual is None:
        return {
            "status": "FAIL",
            "expected": expected,
            "actual": None,
            "reason": "Field has no value"
        }

    if compare_values(expected, actual, rule):
        return {
            "status": "PASS",
            "expected": expected,
            "actual": actual,
            "reason": None
        }

    return {
        "status": "FAIL",
        "expected": expected,
        "actual": actual,
        "reason": f"Expected {expected}, but agent returned {actual}"
    }