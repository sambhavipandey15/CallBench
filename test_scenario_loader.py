import unittest
from pathlib import Path
from scenario_loader import load_scenario


class TestScenarioLoader(unittest.TestCase):

    def test_load_valid_scenario(self):
        path = Path(__file__).resolve().parent / "scenarios" / "recruitment.json"

        scenario = load_scenario(path)

        self.assertEqual(scenario["ground_truth"]["name"], "Rahul")
        self.assertEqual(len(scenario["fields"]), 3)
        self.assertEqual(len(scenario["test_cases"]), 5)


if __name__ == "__main__":
    unittest.main()