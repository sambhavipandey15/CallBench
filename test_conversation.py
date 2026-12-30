import unittest

from reference_agent import ReferenceAgent
from simulated_caller import SimulatedCaller
from conversation_runner import run_conversation
from conversation_evaluation import evaluate_conversation


class TestConversation(unittest.TestCase):

    def setUp(self):
        self.ground_truth = {
            "name": "Rahul",
            "role": "Backend Developer"
        }

        self.agent = ReferenceAgent()
        self.caller = SimulatedCaller(self.ground_truth)
        self.fields = ["name", "role"]

    def test_successful_conversation(self):
        result = evaluate_conversation(
            self.agent,
            self.caller,
            self.ground_truth,
            self.fields
        )

        self.assertEqual(result["status"], "PASS")

    def test_premature_termination(self):
        result = evaluate_conversation(
            self.agent,
            self.caller,
            self.ground_truth,
            self.fields,
            max_turns=1
        )

        self.assertEqual(result["status"], "FAIL")

        self.assertEqual(
            result["conversation"]["termination_reason"],
            "max_turns_reached"
        )

    def test_missing_information(self):
        caller = SimulatedCaller({"name": "Rahul"})

        result = evaluate_conversation(
            self.agent,
            caller,
            self.ground_truth,
            self.fields
        )

        self.assertEqual(
            result["evaluation"]["field_results"]["role"]["status"],
            "FAIL"
        )

    def test_invalid_turn_limit(self):
        with self.assertRaises(ValueError):
            run_conversation(
                self.agent,
                self.caller,
                max_turns=0
            )

    def test_state_reset(self):
        run_conversation(self.agent, self.caller)

        new_caller = SimulatedCaller({"name": "Simran"})

        result = run_conversation(
            self.agent,
            new_caller,
            max_turns=1
        )

        self.assertEqual(
            result["agent_output"],
            {"name": "Simran"}
        )

    def test_transcript_recording(self):
        result = run_conversation(self.agent, self.caller)

        expected = [
            {"role": "agent", "content": "What is your name?"},
            {"role": "caller", "content": "Rahul"},
            {"role": "agent", "content": "What is your current role?"},
            {"role": "caller", "content": "Backend Developer"}
        ]

        self.assertEqual(result["transcript"], expected)
        self.assertEqual(result["turn_count"], 2)

    def test_unknown_question(self):
        answer = self.caller.respond("Where do you live?")

        self.assertEqual(
            answer,
            "Could you please clarify your question?"
        )

    def test_incomplete_conversation_with_matching_fields(self):
        result = evaluate_conversation(
            self.agent,
            self.caller,
            self.ground_truth,
            ["name"],
            max_turns=1
        )

        self.assertEqual(result["evaluation"]["status"], "PASS")
        self.assertEqual(result["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()