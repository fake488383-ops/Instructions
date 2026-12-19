from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

SERVER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVER_DIR))
import Server as server


class TaskEvidenceGatewayTests(unittest.TestCase):
    def setUp(self):
        self.session = server._empty_session()
        self.session_patch = patch.object(server, "SESSION", self.session)
        self.session_patch.start()
        self.save_patch = patch.object(server, "_save_session")
        self.save_patch.start()
        server.verify_agent_connection("unit-test-client")

    def tearDown(self):
        self.save_patch.stop()
        self.session_patch.stop()

    def test_all_25_assess_but_only_selected_domain_engineers_implement(self):
        created = server.start_task("IS-UNIT-001", "Implement a frontend component")
        self.assertEqual(created["selected_engineers"], [])
        self.assertEqual(created["implementation_assignment_status"], "PENDING_ASSESSMENTS")
        self.assertEqual(created["required_engineer_assessments"], 25)
        for role in server.ENGINEER_NAMES:
            decision = "IMPLEMENT" if role == "Frontend Engineer" else "NO_ACTION_REQUIRED"
            server.record_agent_activity("IS-UNIT-001", "assessment", role, decision,
                f"{role} domain assessed: {decision}", f"Evidence from {role} domain review")
        with self.assertRaises(ValueError):
            server.assign_implementation_engineers("IS-UNIT-001", ["Backend Engineer"])
        for index, role in enumerate(server.ENGINEER_NAMES):
            server.record_assessment_dispatch_receipt(
                "IS-UNIT-001", role, f"exec-{index}", f"worker-{index}", "parallel-session-1",
                "2026-12-19T10:00:00+00:00", "2026-12-19T10:05:00+00:00", f"dispatch-log:{index}"
            )
        server.record_engineer_preflight(
            "IS-UNIT-001", "Frontend Engineer", "READY",
            {"frontend-build": "AVAILABLE"}, {"workspace.write": "AVAILABLE"},
            {"node": "AVAILABLE"}, "preflight-log:frontend"
        )
        assigned = server.assign_implementation_engineers("IS-UNIT-001", ["Frontend Engineer"])
        self.assertEqual(assigned["selected_engineers"], ["Frontend Engineer"])
        server.record_agent_activity("IS-UNIT-001", "self_test", "Frontend Engineer", "PASS",
            "Focused checks passed", "Frontend lint and component test passed")
        with self.assertRaises(ValueError):
            server.record_agent_activity("IS-UNIT-001", "self_test", "Backend Engineer", "PASS",
                "Not assigned", "No implementation assignment")
        status = server.get_workflow_status("IS-UNIT-001")
        self.assertEqual(status["engineers_required"], 25)
        self.assertEqual(status["engineers_assessed"], 25)
        self.assertEqual(status["assessment_decisions"]["Frontend Engineer"]["decision"], "IMPLEMENT")
        self.assertEqual(len(status["dispatch_receipts"]), 25)
        self.assertEqual(status["domain_preflight"]["Frontend Engineer"]["status"], "READY")
        self.assertEqual(status["implementation_engineers_required"], 1)

    def test_implementation_requires_real_dispatch_receipts_and_preflight(self):
        server.start_task("IS-UNIT-006", "Implement a backend change")
        for role in server.ENGINEER_NAMES:
            decision = "IMPLEMENT" if role == "Backend Engineer" else "NO_ACTION_REQUIRED"
            server.record_agent_activity("IS-UNIT-006", "assessment", role, decision,
                f"{role} reviewed task", f"{role} evidence")
        with self.assertRaisesRegex(ValueError, "dispatch receipts"):
            server.assign_implementation_engineers("IS-UNIT-006", ["Backend Engineer"])
        for index, role in enumerate(server.ENGINEER_NAMES):
            server.record_assessment_dispatch_receipt(
                "IS-UNIT-006", role, f"exec-{index}", f"worker-{index}", "parallel-session-2",
                "2026-12-19T10:00:00+00:00", "2026-12-19T10:05:00+00:00", f"dispatch-log:{index}"
            )
        with self.assertRaisesRegex(ValueError, "preflight"):
            server.assign_implementation_engineers("IS-UNIT-006", ["Backend Engineer"])

    def test_engineer_context_loads_experience_and_computes_preflight(self):
        result = server.get_engineer_execution_context(
            "Backend Engineer", ["api-design"],
            {"domain_capabilities": {"discovered_capabilities": [
                {"name": "api-design", "status": "VERIFIED"}
            ], "starter_capability_categories": {}}},
            ["workspace.write"], ["workspace.write"],
            ["python"], ["python"], "Backend"
        )
        self.assertEqual(result["experience_store_status"], "LOADED")
        self.assertEqual(result["preflight"]["status"], "READY")
        self.assertTrue(result["execution_allowed"])

    def test_unselected_engineer_can_submit_assessment(self):
        server.start_task("IS-UNIT-002", "Implement a frontend component")
        result = server.record_agent_activity("IS-UNIT-002", "assessment", "Architecture Engineer", "NO_ACTION_REQUIRED",
            "No architecture changes required", "Reviewed architecture boundaries; no change needed")
        self.assertTrue(result["recorded"])

    def test_assessments_must_follow_canonical_order_and_be_unique(self):
        server.start_task("IS-UNIT-003", "Inspect a task")
        with self.assertRaises(ValueError):
            server.record_agent_activity("IS-UNIT-003", "assessment", "Backend Engineer", "IMPLEMENT",
                "Out of order", "Role-specific evidence")
        server.record_agent_activity("IS-UNIT-003", "assessment", "Architecture Engineer", "NO_ACTION_REQUIRED",
            "Architecture assessed", "Architecture evidence")
        with self.assertRaises(ValueError):
            server.record_agent_activity("IS-UNIT-003", "assessment", "Architecture Engineer", "NO_ACTION_REQUIRED",
                "Duplicate", "Duplicate evidence")

    def test_implementation_assignment_is_blocked_until_all_25_assessments(self):
        server.start_task("IS-UNIT-004", "Implement a backend change")
        with self.assertRaises(ValueError):
            server.assign_implementation_engineers("IS-UNIT-004", ["Backend Engineer"])
        with self.assertRaises(ValueError):
            server.record_agent_activity("IS-UNIT-004", "self_test", "Backend Engineer", "PASS",
                "Premature test", "No assessment completion")
        with self.assertRaises(ValueError):
            server.record_agent_activity("IS-UNIT-004", "execution", "AI Agent", "IN_PROGRESS",
                "Premature execution", "Assessment incomplete")
        with self.assertRaises(ValueError):
            server.submit_engineer_report("IS-UNIT-004", "Backend Engineer", "PASS",
                "Premature implementation", [], "PASS", ["unit test"], ["test output"], ["change evidence"])

    def test_blocked_assessment_prevents_implementation_assignment(self):
        server.start_task("IS-UNIT-005", "Implement a backend change")
        for role in server.ENGINEER_NAMES:
            decision = "BLOCKED" if role == "Security Engineer" else "NO_ACTION_REQUIRED"
            server.record_agent_activity("IS-UNIT-005", "assessment", role, decision,
                f"{role} assessment decision", f"{role} evidence")
        with self.assertRaises(ValueError):
            server.assign_implementation_engineers("IS-UNIT-005", [])

    def test_mcp_server_does_not_expose_report_file_generator(self):
        self.assertFalse(hasattr(server, "generate_task_final_report"))
        self.assertNotIn("generate_task_final_report", server.get_system_capabilities()["available_tools"])
        self.assertEqual(len(server.ENGINEER_NAMES), 25)

    def test_autonomous_contract_uses_intelligent_agent_coordination(self):
        contract = server.autonomous_workflow_contract()
        self.assertEqual(contract["status"], "EXECUTION_REQUIRED")
        self.assertEqual(contract["engineer_count"], 25)
        self.assertEqual(contract["coordination_owner"], "Intelligent Agent")
        self.assertIn("launch_project_application", server.get_system_capabilities()["available_tools"])
        self.assertIn("install_python_packages", server.get_system_capabilities()["available_tools"])

    def test_readiness_tool_returns_evidence_without_declaring_ready(self):
        report = server.get_readiness_report()
        self.assertNotIn("development_ready", report)
        self.assertEqual(report["engineer_roles_required"], 25)

    def test_readiness_does_not_accept_no_change_as_activation(self):
        with self.assertRaises(ValueError):
            server.record_engineer_readiness("Architecture Engineer", "NO_CHANGE", "No activation performed")


if __name__ == "__main__":
    unittest.main()
