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
                "latest_evidence": {"summary": "Administrator permission unavailable", "external_blocker_proven": True},
            }]
        })
        self.assertEqual(result["status"], "EXTERNAL_BLOCKER")
        self.assertEqual(result["external_blocker_count"], 1)
        self.assertFalse(result["plans"][0]["host_execution_required"])


    def test_mcp_failure_is_brain_owned_and_host_executed_by_ide_agent(self):
        result = MODULE.analyze_failure({
            "failed_checks": [{
                "check_id": "mcp_live_connection",
                "owner": "Connected IDE AI Agent",
                "result": "FAIL",
                "attempts": [],
                "latest_evidence": {"summary": "MCP handshake failed"},
            }]
        })
        plan = result["plans"][0]
        self.assertEqual(plan["owner"], "Intelligent Brain")
        self.assertEqual(plan["execution_actor"], "Connected IDE AI Agent")
        self.assertEqual(plan["failure_scope"], "INTELLIGENT_AGENT_SYSTEM")
        self.assertEqual(plan["classification"], "RECOVERABLE_FAILURE")

    def test_project_failure_routes_to_responsible_domain_engineer(self):
        result = MODULE.analyze_failure({
            "failed_checks": [{
                "check_id": "project_backend_api",
                "owner": "Backend Engineer",
                "result": "FAIL",
                "attempts": [],
                "latest_evidence": {"summary": "Project API test failed"},
            }]
        })
        plan = result["plans"][0]
        self.assertEqual(plan["owner"], "Backend Engineer")
        self.assertEqual(plan["execution_actor"], "Connected IDE AI Agent")
        self.assertEqual(plan["failure_scope"], "PROJECT_DOMAIN")

    def test_unproven_blocked_mcp_failure_remains_recoverable(self):
        result = MODULE.analyze_failure({
            "failed_checks": [{
                "check_id": "mcp_live_connection",
                "owner": "Connected IDE AI Agent",
                "result": "BLOCKED",
                "attempts": [],
                "latest_evidence": {"summary": "Handshake failed; alternate route not checked"},
            }]
        })
        self.assertEqual(result["status"], "RECOVERY_REQUIRED")
        self.assertEqual(result["plans"][0]["classification"], "RECOVERABLE_FAILURE")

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
