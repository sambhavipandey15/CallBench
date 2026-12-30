
import unittest
from comparators import compare_values, validate_rule
from runner import run_suite


class TestComparators(unittest.TestCase):

    def test_exact_match(self):
        self.assertTrue(compare_values(18, 18))
        self.assertFalse(compare_values(18, 25))
        self.assertFalse(compare_values(18, "18"))

    def test_case_insensitive(self):
        rule = {"type": "case_insensitive"}

        self.assertTrue(compare_values("Rahul", "rahul", rule))
        self.assertTrue(compare_values("Rahul", "RAHUL", rule))
        self.assertFalse(compare_values("Rahul", "Simran", rule))

    def test_case_insensitive_invalid_type(self):
        rule = {"type": "case_insensitive"}

        self.assertFalse(compare_values("Rahul", 123, rule))

    def test_numeric_tolerance(self):
        rule = {
            "type": "numeric_tolerance",
            "tolerance": 0.5
        }

        self.assertTrue(compare_values(18, 18.2, rule))
        self.assertTrue(compare_values(18, 18.5, rule))
        self.assertFalse(compare_values(18, 19, rule))

    def test_invalid_numeric_value(self):
        rule = {
            "type": "numeric_tolerance",
            "tolerance": 0.5
        }

        for value in ["18", None, True, float("inf"), float("nan")]:
            with self.subTest(value=value):
                self.assertFalse(compare_values(18, value, rule))

    def test_unsupported_rule(self):
        with self.assertRaises(ValueError):
            validate_rule({"type": "unknown"})

    def test_invalid_tolerance(self):
        for tolerance in [-1, "0.5", True, float("inf"), float("nan")]:
            with self.subTest(tolerance=tolerance):
                with self.assertRaises(ValueError):
                    validate_rule({
                        "type": "numeric_tolerance",
                        "tolerance": tolerance
                    })

    def test_missing_tolerance(self):
        with self.assertRaises(ValueError):
            validate_rule({"type": "numeric_tolerance"})

    def test_unknown_rule_field(self):
        with self.assertRaises(ValueError):
            run_suite(
                {"salary": 18},
                [],
                ["salary"],
                {"name": {"type": "case_insensitive"}}
            )

    def test_incompatible_ground_truth(self):
        with self.assertRaises(ValueError):
            run_suite(
                {"salary": 18},
                [],
                ["salary"],
                {"salary": {"type": "case_insensitive"}}
            )

    def test_rule_integration(self):
        ground_truth = {"name": "Rahul"}

        test_cases = [
            {
                "name": "Different Capitalization",
                "agent_output": {"name": "rahul"}
            }
        ]

        rules = {
            "name": {"type": "case_insensitive"}
        }

        report = run_suite(
            ground_truth, test_cases, ["name"], rules
        )

        self.assertEqual(report["passed_tests"], 1)
        self.assertEqual(report["pass_rate"], 100.0)


if __name__ == "__main__":
    unittest.main()

