import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "subject-and-preview" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "subject-and-preview" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_subject_and_preview", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'topic': 'invoice due',
 'subject': 'Hello there friend',
 'preview': 'INV-104 is still open if you have a minute.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("missing word" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
