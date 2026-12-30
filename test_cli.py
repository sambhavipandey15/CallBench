
import unittest
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


PROJECT_ROOT = Path(__file__).resolve().parent


class TestCLI(unittest.TestCase):

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(PROJECT_ROOT / "main.py"), *args],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True
        )

    def test_help_command(self):
        result = self.run_cli("--help")

        self.assertEqual(result.returncode, 0)
        self.assertIn("--scenario", result.stdout)

    def test_default_scenario(self):
        result = self.run_cli()

        self.assertEqual(result.returncode, 0)
        self.assertIn("Pass rate: 20.00%", result.stdout)

    def test_custom_scenario(self):
        result = self.run_cli(
            "--scenario",
            "scenarios/flexible_recruitment.json"
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Pass rate: 50.00%", result.stdout)

    def test_missing_scenario(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "missing.json"

            result = self.run_cli("--scenario", str(path))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Scenario file not found", result.stderr)


if __name__ == "__main__":
    unittest.main()
