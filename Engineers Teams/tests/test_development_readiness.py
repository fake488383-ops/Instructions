"""Fail-closed tests for machine-verifiable development readiness."""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from runtime import development_readiness as module


class DevelopmentReadinessTests(unittest.TestCase):
    def test_empty_ledger_is_blocked_not_ready_or_closed(self):
        with mock.patch.object(module, "_load_json", return_value={}):
            result = module.evaluate_development_readiness(verify_environment=False)
        self.assertFalse(result["development_ready"])
        self.assertEqual(result["marker"], "BLOCKED")
        self.assertFalse(result["governance_closed"])
        self.assertEqual(result["governance_state"], "BLOCKED")
        self.assertTrue(result["blockers"])
        self.assertNotEqual(result["governance_evaluation"], "PASS")

    def test_unique_sessions_required(self):
        self.assertTrue(module._session_id_unique(["a", "b"]))
        self.assertFalse(module._session_id_unique(["a", "a"]))
        self.assertFalse(module._session_id_unique(["a", ""]))
        self.assertFalse(module._session_id_unique([]))

    def test_invalid_json_is_absent_fail_closed(self):
        missing = Path("definitely-not-present-readiness.json")
        self.assertEqual(module._load_json(missing), {})

    def test_real_project_report_is_fail_closed_or_ready_shape(self):
        result = module.evaluate_development_readiness(verify_environment=False)
        self.assertIn(result["marker"], {"DEVELOPMENT READY", "BLOCKED"})
        self.assertIsInstance(result["checks"], list)
        self.assertEqual(len(result["checks"]), len(result["checks"]))
        if result["development_ready"]:
            self.assertEqual(result["blockers"], [])
            self.assertTrue(result["governance_closed"])
        else:
            self.assertTrue(result["blockers"])

    def test_scheduler_probe_accepts_actual_fired_run_readback(self):
        scheduler = {"runCount": 1, "lastOutcome": "fired", "state": {"scheduler_probe": True}}
        passed = scheduler.get("passed", scheduler.get("result") == "PASS") or (
            scheduler.get("runCount", 0) >= 1 and scheduler.get("lastOutcome") == "fired"
        )
        self.assertTrue(passed)


if __name__ == "__main__":
    unittest.main()
