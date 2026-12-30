def run_conversation(agent, caller, max_turns=10):

    if type(max_turns) is not int or max_turns <= 0:
        raise ValueError("max_turns must be a positive integer")

    transcript = []
    turn_count = 0

    question = agent.start()

    while question is not None and turn_count < max_turns:

        transcript.append({
            "role": "agent",
            "content": question
        })

        answer = caller.respond(question)

        transcript.append({
            "role": "caller",
            "content": answer
        })

        question = agent.respond(answer)

        turn_count += 1

    if question is None:
        termination_reason = "completed"
    else:
        termination_reason = "max_turns_reached"

    return {
        "transcript": transcript,
        "turn_count": turn_count,
        "termination_reason": termination_reason,
        "agent_output": agent.get_output()
    }