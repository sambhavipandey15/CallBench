
import unittest
from runner import run_test, run_suite


class TestValidation(unittest.TestCase):

    def test_invalid_ground_truth(self):
        with self.assertRaises(ValueError):
            run_suite(None, [], ["salary"])

    def test_empty_fields(self):
        with self.assertRaises(ValueError):
            run_suite({"salary": 18}, [], [])

    def test_missing_ground_truth_field(self):
        with self.assertRaises(ValueError):
            run_suite({"salary": 18}, [], ["name"])

    def test_duplicate_fields(self):
        with self.assertRaises(ValueError):
            run_suite(
                {"salary": 18}, [], ["salary", "salary"]
            )

    def test_missing_test_name(self):
        test = {
            "agent_output": {"salary": 18}
        }

        with self.assertRaises(ValueError):
            run_test({"salary": 18}, test, ["salary"])

    def test_missing_agent_output(self):
        test = {"name": "Salary Test"}

        with self.assertRaises(ValueError):
            run_test({"salary": 18}, test, ["salary"])

    def test_invalid_agent_output(self):
        test = {
            "name": "Invalid Response",
            "agent_output": "18"
        }

        with self.assertRaises(ValueError):
            run_test({"salary": 18}, test, ["salary"])

    def test_invalid_test_cases(self):
        with self.assertRaises(ValueError):
            run_suite({"salary": 18}, None, ["salary"])

    def test_empty_agent_response(self):
        test = {
            "name": "Empty Response",
            "agent_output": {}
        }

        result = run_test(
            {"salary": 18}, test, ["salary"]
        )

        self.assertEqual(result["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
