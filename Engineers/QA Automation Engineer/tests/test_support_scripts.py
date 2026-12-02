import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import unittest
from evidence_report import build_report
from risk_planner import assess
from project_discovery import discover

class SupportScriptTests(unittest.TestCase):
    def test_evidence_report_never_marks_blocked_suite_pass(self):
        report = build_report("sample", [{"name": "exe launch", "status": "BLOCKED", "notes": "no Windows runtime"}])
        self.assertEqual(report["overall_status"], "PARTIAL")

    def test_evidence_report_rejects_unknown_status(self):
        with self.assertRaises(ValueError):
            build_report("sample", [{"name": "x", "status": "MAGIC PASS"}])

    def test_risk_planner_flags_security_and_native(self):
        result = assess("Qt C++ change handles authentication token")
        categories = {item["category"] for item in result["risks"]}
        self.assertIn("security", categories)
        self.assertIn("runtime", categories)

    def test_project_discovery_reports_missing_repo_safely(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = discover(tmp)
            self.assertFalse(result["engineers_root_present"])
            self.assertEqual(result["engineer_count"], 0)

if __name__ == "__main__":
    unittest.main()
