import subprocess
import tempfile
import unittest
from pathlib import Path


class CheckTests(unittest.TestCase):
    def check(self, data, code, message, config='[types]\nPORT="integer"'):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".env.example").write_text("PORT=\nTOKEN=\n")
            (root / ".env").write_text(data)
            (root / "envdoctor.toml").write_text(config)
            result = subprocess.run(["envdoctor", "check"], cwd=root,
                                    capture_output=True, text=True)
            output = result.stdout + result.stderr
            self.assertNotIn("private123", output)
            self.assertEqual(result.returncode, code, output)
            self.assertIn(message, output)

    def test_valid(self):
        self.check("export PORT=80\nTOKEN='private123 # ok'", 0, "OK")

    def test_missing(self):
        self.check("PORT=80", 1, "missing")

    def test_empty(self):
        self.check("PORT=80\nTOKEN=", 1, "empty")

    def test_integer(self):
        self.check("PORT=private123", 1, "expected an integer")

    def test_boolean(self):
        self.check("TOKEN=private123", 1, "expected a boolean", '[types]\nTOKEN="boolean"')

    def test_duplicate_identifies_key_and_file_without_values(self):
        for flag, name in [("--example", "sample config"), ("--env", "local config")]:
            with self.subTest(flag=flag), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                (root / ".env.example").write_text("REGION=\n")
                (root / name).write_text("REGION=first_value\nPORT=80\nREGION=second_value\n")
                result = subprocess.run(
                    ["envdoctor", "check", flag, name], cwd=root,
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("Duplicate key", result.stderr)
                self.assertIn("REGION", result.stderr)
                self.assertIn(name, result.stderr)
                self.assertIn("line 3", result.stderr)
                self.assertNotIn("first_value", result.stderr)
                self.assertNotIn("second_value", result.stderr)

    def test_invalid_file(self):
        self.check("TOKEN='private123", 2, "Invalid entry")

    def test_invalid_config(self):
        self.check("", 2, "Invalid TOML", "private123=")
