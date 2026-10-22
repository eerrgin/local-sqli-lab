import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scanner import scan


class LabTests(unittest.TestCase):
    def test_detects_intentionally_unsafe_example(self):
        findings = scan(ROOT / "vulnerable_demo.py")
        self.assertTrue(findings)
        self.assertIn("SQL sorgusunda string birleştirme", findings[0]["title"])

    def test_fixed_example_uses_parameter_placeholder(self):
        source = (ROOT / "fixed_demo.py").read_text(encoding="utf-8")
        self.assertIn("WHERE username = ?", source)
        self.assertNotIn(" + username", source)


if __name__ == "__main__":
    unittest.main()
