import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from scenario_loader import load_scenario


class TestScenarioLoader(unittest.TestCase):

    def test_load_valid_scenario(self):
        path = Path(__file__).resolve().parent / "scenarios" / "recruitment.json"

        scenario = load_scenario(path)

        self.assertEqual(scenario["ground_truth"]["name"], "Rahul")
        self.assertEqual(len(scenario["fields"]), 3)
        self.assertEqual(len(scenario["test_cases"]), 5)

    def test_missing_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "missing.json"

            with self.assertRaises(FileNotFoundError):
                load_scenario(path)

    def test_invalid_json(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            path.write_text('{"name":', encoding="utf-8")

            with self.assertRaises(ValueError):
                load_scenario(path)

    def test_missing_required_key(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "incomplete.json"
            path.write_text('{"ground_truth": {}}', encoding="utf-8")

            with self.assertRaises(ValueError):
                load_scenario(path)

    def test_invalid_root_type(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "array.json"
            path.write_text("[]", encoding="utf-8")

            with self.assertRaises(ValueError):
                load_scenario(path)


if __name__ == "__main__":
    unittest.main()