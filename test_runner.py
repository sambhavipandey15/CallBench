import unittest
from runner import run_test, run_suite


class TestRunner(unittest.TestCase):

    def test_correct_response(self):
        ground_truth = {"salary": 18}
        test = {
            "name": "Correct Salary",
            "agent_output": {"salary": 18}
        }

        result = run_test(ground_truth, test, ["salary"])

        self.assertEqual(result["status"], "PASS")

    def test_incorrect_response(self):
        ground_truth = {"salary": 18}
        test = {
            "name": "Wrong Salary",
            "agent_output": {"salary": 25}
        }

        result = run_test(ground_truth, test, ["salary"])

        self.assertEqual(result["status"], "FAIL")

    def test_multiple_fields(self):
        ground_truth = {"name": "Rahul", "salary": 18}
        test = {
            "name": "Partial Failure",
            "agent_output": {"name": "Rahul", "salary": 25}
        }

        result = run_test(
            ground_truth, test, ["name", "salary"]
        )

        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(
            result["field_results"]["name"]["status"], "PASS"
        )
        self.assertEqual(
            result["field_results"]["salary"]["status"], "FAIL"
        )

    def test_suite_statistics(self):
        ground_truth = {"salary": 18}

        test_cases = [
            {
                "name": "Correct Salary",
                "agent_output": {"salary": 18}
            },
            {
                "name": "Wrong Salary",
                "agent_output": {"salary": 25}
            }
        ]

        report = run_suite(
            ground_truth, test_cases, ["salary"]
        )

        self.assertEqual(report["total_tests"], 2)
        self.assertEqual(report["passed_tests"], 1)
        self.assertEqual(report["failed_tests"], 1)
        self.assertEqual(report["pass_rate"], 50.0)
        self.assertEqual(len(report["test_results"]), 2)

    def test_empty_suite(self):
        report = run_suite(
            {"salary": 18}, [], ["salary"]
        )

        self.assertEqual(report["total_tests"], 0)
        self.assertEqual(report["passed_tests"], 0)
        self.assertEqual(report["failed_tests"], 0)
        self.assertEqual(report["pass_rate"], 0.0)
        self.assertEqual(report["test_results"], [])


if __name__ == "__main__":
    unittest.main()