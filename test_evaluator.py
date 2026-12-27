import unittest
from evaluator import evaluate_field


class TestEvaluator(unittest.TestCase):

    def test_correct_value(self):
        ground_truth = {"salary": 18}
        agent_output = {"salary": 18}

        result = evaluate_field(ground_truth, agent_output, "salary")

        self.assertEqual(result["status"], "PASS")

    def test_incorrect_value(self):
        ground_truth = {"salary": 18}
        agent_output = {"salary": 25}

        result = evaluate_field(ground_truth, agent_output, "salary")

        self.assertEqual(result["status"], "FAIL")

    def test_missing_field(self):
        ground_truth = {"salary": 18}
        agent_output = {}

        result = evaluate_field(ground_truth, agent_output, "salary")

        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["reason"], "Required field was not collected")

    def test_empty_value(self):
        ground_truth = {"salary": 18}
        agent_output = {"salary": None}

        result = evaluate_field(ground_truth, agent_output, "salary")

        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["reason"], "Field has no value")


if __name__ == "__main__":
    unittest.main()