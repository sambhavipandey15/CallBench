def evaluate_field(ground_truth, agent_output, field):
    if field not in agent_output:
        return {
            "status": "FAIL",
            "expected": ground_truth[field],
            "actual": None,
            "reason": "Required field was not collected"
        }

    elif agent_output[field] is None:
        return {
            "status": "FAIL",
            "expected": ground_truth[field],
            "actual": None,
            "reason": "Field has no value"
        }

    elif ground_truth[field] == agent_output[field]:
        return {
            "status": "PASS",
            "expected": ground_truth[field],
            "actual": agent_output[field],
            "reason": None
        }

    else:
        return {
            "status": "FAIL",
            "expected": ground_truth[field],
            "actual": agent_output[field],
            "reason": f"Expected {ground_truth[field]}, but agent returned {agent_output[field]}"
            
            
        }   