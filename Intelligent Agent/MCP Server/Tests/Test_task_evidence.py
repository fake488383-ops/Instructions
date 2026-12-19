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

    def _task_with_assessments(self, task_id="IS-UNIT-001"):
        server.start_task(task_id, "Review a bounded project change")
        for role in server.ENGINEER_NAMES:
            decision = "IMPLEMENT" if role == "Frontend Engineer" else "NO_ACTION_REQUIRED"
            server.record_agent_activity(
                task_id, "assessment", role, decision,
                f"{role} domain assessed: {decision}",
                f"Evidence from {role} domain review",
            )
        return task_id

    def test_mcp_stores_all_25_assessments_without_owning_workflow_order(self):
        task_id = "IS-UNIT-001"
        server.start_task(task_id, "Review a bounded project change")
        # MCP stores arrival evidence; Intelligent Agent owns cohort sequencing.
        server.record_agent_activity(
            task_id, "assessment", "Backend Engineer", "NO_ACTION_REQUIRED",
            "Backend reviewed the task", "Backend assessment evidence",
        )
        for role in server.ENGINEER_NAMES:
            if role == "Backend Engineer":
                continue
            server.record_agent_activity(
                task_id, "assessment", role, "NO_ACTION_REQUIRED",
                f"{role} reviewed the task", f"{role} assessment evidence",
            )
        status = server.get_workflow_status(task_id)
        self.assertEqual(status["engineers_required"], 25)
        self.assertEqual(status["engineers_assessed"], 25)
        self.assertEqual(status["assessment_decisions"]["Backend Engineer"]["decision"], "NO_ACTION_REQUIRED")

    def test_duplicate_assessment_is_rejected_but_canonical_arrival_order_is_not_enforced(self):
        task_id = "IS-UNIT-002"
        server.start_task(task_id, "Inspect a task")
        server.record_agent_activity(
            task_id, "assessment", "Security Engineer", "NO_ACTION_REQUIRED",
            "Security reviewed", "Security evidence",
        )
        with self.assertRaises(ValueError):
            server.record_agent_activity(
                task_id, "assessment", "Security Engineer", "NO_ACTION_REQUIRED",
                "Duplicate", "Duplicate evidence",
            )

    def test_assignment_tool_only_stores_unverified_agent_request(self):
        task_id = "IS-UNIT-003"
        server.start_task(task_id, "Implement a frontend component")
        result = server.assign_implementation_engineers(task_id, ["Frontend Engineer"])
        self.assertEqual(result["status"], "SUBMITTED_UNVERIFIED")
        self.assertEqual(result["requested_implementation_engineers"], ["Frontend Engineer"])
        self.assertEqual(self.session["tasks"][task_id]["selected_engineers"], [])
        self.assertEqual(self.session["tasks"][task_id]["implementation_assignment_status"], "SUBMITTED_UNVERIFIED")

    def test_caller_supplied_dispatch_receipt_is_never_treated_as_proof(self):
        task_id = "IS-UNIT-004"
        server.start_task(task_id, "Assess parallel dispatch")
        result = server.record_assessment_dispatch_receipt(
            task_id, "Backend Engineer", "fake-exec", "fake-worker", "fake-session",
            "2026-12-19T10:00:00+00:00", "2026-12-19T10:05:00+00:00", "made-up-log",
        )
        self.assertEqual(result["status"], "UNVERIFIED_RECEIPT_RECORDED")
        saved = self.session["tasks"][task_id]["dispatch_receipts"]["Backend Engineer"]
        self.assertEqual(saved["verification_status"], "UNVERIFIED")

    def test_ready_preflight_rejects_empty_categories_and_requires_exact_manifest(self):
        task_id = self._task_with_assessments("IS-UNIT-005")
        with self.assertRaises(ValueError):
            server.record_engineer_preflight(
                task_id, "Frontend Engineer", "READY", {}, {}, {}, {},
                "preflight-log:empty",
                {"capabilities": ["frontend"], "permission_scopes": ["workspace.write"],
                 "domain_permissions": ["write_frontend"], "host_tools": ["python"]},
            )
        with self.assertRaises(ValueError):
            server.record_engineer_preflight(
                task_id, "Frontend Engineer", "READY",
                {"frontend": "AVAILABLE", "extra": "AVAILABLE"},
                {"workspace.write": "AVAILABLE"},
                {"write_frontend": "AVAILABLE"}, {"python": "AVAILABLE"},
                "preflight-log:mismatch",
                {"capabilities": ["frontend"], "permission_scopes": ["workspace.write"],
                 "domain_permissions": ["write_frontend"], "host_tools": ["python"]},
            )

    def test_engineer_context_requires_explicit_task_requirements(self):
        with self.assertRaises(ValueError):
            server.get_engineer_execution_context(
                "Backend Engineer", [], ["workspace.write"], ["python"],
                ["read_project_files"], "Backend",
            )
        result = server.get_engineer_execution_context(
            "Backend Engineer", ["api_design"], ["workspace.write"],
            ["python"], ["read_project_files"], "Backend",
        )
        self.assertEqual(result["experience_store_status"], "LOADED")
        self.assertEqual(result["required_manifest"]["capabilities"], ["api_design"])
        self.assertEqual(result["required_manifest"]["domain_permissions"], ["read_project_files"])
        self.assertIn("domain_capabilities", result["capability_registry"])
        self.assertIn("workspace.write", result["granted_scopes"])
        self.assertEqual(result["preflight_owner"], "Intelligent Agent")
        self.assertEqual(result["independent_validator"], "Monitor")
        self.assertNotIn("execution_allowed", result)

    def test_mcp_records_execution_activity_without_claiming_gate_acceptance(self):
        task_id = "IS-UNIT-006"
        server.start_task(task_id, "Test passive activity storage")
        result = server.record_agent_activity(
            task_id, "execution", "Backend Engineer", "IN_PROGRESS",
            "Raw activity received", "Activity evidence",
        )
        self.assertTrue(result["recorded"])
        self.assertIn("passive evidence storage", result["note"].lower())

    def test_engineer_report_is_raw_evidence_not_an_assignment_gate(self):
        task_id = "IS-UNIT-007"
        server.start_task(task_id, "Record a report")
        result = server.submit_engineer_report(
            task_id, "Backend Engineer", "PASS", "Completed bounded work",
            ["src/api.py"], "PASS", ["python -m unittest"], ["exit code 0"],
            ["test output", "diff evidence"],
        )
        self.assertTrue(result["stored"])
        self.assertEqual(self.session["tasks"][task_id]["engineer_reports"]["Backend Engineer"]["status"], "PASS")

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
