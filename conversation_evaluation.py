from conversation_runner import run_conversation
from runner import run_test


def evaluate_conversation(
    agent,
    caller,
    ground_truth,
    fields,
    max_turns=10,
    rules=None
):
    conversation = run_conversation(
        agent, caller, max_turns
    )

    test_case = {
        "name": "Simulated conversation",
        "agent_output": conversation["agent_output"]
    }

    evaluation = run_test(
        ground_truth, test_case, fields, rules
    )

    if conversation["termination_reason"] != "completed":
        overall_status = "FAIL"
    else:
        overall_status = evaluation["status"]

    return {
        "status": overall_status,
        "conversation": conversation,
        "evaluation": evaluation
    }
