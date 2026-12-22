"""Tests for Intelligent Brain's autonomous recovery capability."""
import importlib.util
import unittest
from pathlib import Path

CAPABILITY_PATH = (
    Path(__file__).resolve().parents[1]
    / "Autonomous Evolution"
    / "Autonomous_System_Recovery.py"
)
SPEC = importlib.util.spec_from_file_location("autonomous_system_recovery", CAPABILITY_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class AutonomousRecoveryTests(unittest.TestCase):
    def test_failure_returns_owner_routed_repair_and_retest_plan(self):
        result = MODULE.analyze_failure({
            "failed_checks": [{
                "check_id": "brain_runtime",
                "owner": "Intelligent Brain",
                "result": "FAIL",
                "attempts": [{"result": "FAIL", "evidence": {"summary": "Import failure"}}],
                "latest_evidence": {"summary": "Import failure"},
            }]
        })
        self.assertEqual(result["status"], "RECOVERY_REQUIRED")
        self.assertEqual(result["recoverable_failure_count"], 1)
        self.assertEqual(result["plans"][0]["owner"], "Intelligent Brain")
        self.assertIn("TARGETED_RETEST", result["loop"])
        self.assertFalse(result["execution_claimed"])
        self.assertFalse(result["plans"][0]["execution_claimed"])

    def test_blocked_check_is_preserved_as_external_blocker(self):
        result = MODULE.analyze_failure({
            "failed_checks": [{
                "check_id": "mcp_live_connection",
                "owner": "Connected IDE AI Agent",
                "result": "BLOCKED",
                "attempts": [],
                "latest_evidence": {"summary": "Client restart unavailable"},
            }]
        })
        self.assertEqual(result["status"], "EXTERNAL_BLOCKER")
        self.assertEqual(result["external_blocker_count"], 1)
        self.assertFalse(result["plans"][0]["host_execution_required"])

    def test_invalid_failure_result_is_rejected(self):
        with self.assertRaises(ValueError):
            MODULE.analyze_failure({
                "failed_checks": [{
                    "check_id": "brain_runtime",
                    "owner": "Intelligent Brain",
                    "result": "PASS",
                    "attempts": [],
                }]
            })

    def test_empty_failure_list_is_rejected(self):
        with self.assertRaises(ValueError):
            MODULE.analyze_failure({"failed_checks": []})


if __name__ == "__main__":
    unittest.main()
