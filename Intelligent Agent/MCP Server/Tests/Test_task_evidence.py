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

    def clear_for(self, task_id, engineer, file_path):
        payload = {"decision": "READY_TO_START", "engineer": engineer,
                   "approved_files": [file_path], "execution_dependencies": []}
        return server.record_agent_activity(task_id, "coordination", "Intelligent Brain", "PASS",
            f"{engineer} deliverable cleared after dependency review", __import__("json").dumps(payload))

    def assess_all(self, task_id, decisions=None):
        decisions = decisions or {}
        activities = server._task(task_id).get("activities", [])
        existing_activations = {item.get("actor") for item in activities if item.get("stage") == "activation"}
        existing_assessments = {item.get("actor") for item in activities if item.get("stage") == "assessment"}
        for role in server.ENGINEER_NAMES:
            if role not in existing_activations:
                server.record_agent_activity(task_id, "activation", role, "PASS",
                    f"{role} activated", "Role-specific activation response received")
        for role in server.ENGINEER_NAMES:
            if role in existing_assessments:
                continue
            decision = decisions.get(role, "APPLICABLE")
            payload = {"decision": decision, "findings": ["independent domain review"],
                       "risks": [], "missing_requirements": [], "improvement_proposals": [], "execution_dependencies": []}
            if decision == "NOT_APPLICABLE":
                payload["rationale"] = "No current deliverable belongs to this Engineer's domain."
            if decision == "APPLICABLE":
                payload["technical_plan"] = ["Review and plan domain-owned work"]
                payload["planned_files"] = ["Frontend/button.tsx"] if role in {"Frontend Engineer", "UI-UX Engineer"} else []
            server.record_agent_activity(task_id, "assessment", role, "PASS",
                f"{role} assessment submitted", __import__("json").dumps(payload))

    def test_task_activates_all_domain_engineers_without_preselection(self):
        created = server.start_task("IS-UNIT-001", "Implement a frontend component")
        self.assertEqual(created["selected_engineers"], server.ENGINEER_NAMES[:23])
        self.assertEqual(created["activated_engineer_count"], 25)
        self.assertEqual(created["required_engineer_reports"], 23)
        self.assertEqual(created["qa_engineers_for_final_verification"], server.ENGINEER_NAMES[23:])

        server.record_agent_activity(
            "IS-UNIT-001", "activation", "Frontend Engineer", "PASS",
            "Frontend Engineer activated and acknowledged the task",
            "Role-specific activation response received",
        )
        server.record_agent_activity(
            "IS-UNIT-001", "assessment", "Frontend Engineer", "PASS",
            "Frontend Engineer independently assessed the component",
            __import__("json").dumps({"decision": "APPLICABLE", "findings": ["frontend review"], "risks": [], "missing_requirements": [], "improvement_proposals": [], "execution_dependencies": [], "planned_files": ["src/button.py"], "technical_plan": ["Plan frontend-owned component work"]}),
        )
        with self.assertRaises(PermissionError):
            server.claim_task_file("IS-UNIT-001", "src/button.py", "Frontend Engineer", "global 25/25 gate not met")
        with self.assertRaises(PermissionError):
            self.clear_for("IS-UNIT-001", "Frontend Engineer", "src/button.py")
        self.assess_all("IS-UNIT-001")
        self.clear_for("IS-UNIT-001", "Frontend Engineer", "src/button.py")
        claim = server.claim_task_file("IS-UNIT-001", "src/button.py", "Frontend Engineer", "25/25 gate and dependency clearance granted")
        self.assertTrue(claim["claimed"])
        server.record_agent_activity(
            "IS-UNIT-001", "self_test", "Frontend Engineer", "PASS",
            "Focused checks passed", "Frontend lint and component test passed",
        )
        server.record_automation_qa("IS-UNIT-001", "PASS", "Automated test evidence")
        server.record_manual_qa("IS-UNIT-001", "PASS", "Manual UI evidence")

        status = server.get_workflow_status("IS-UNIT-001")
        self.assertEqual(status["engineers_required"], 23)
        self.assertEqual(status["activated_engineer_count"], 25)
        self.assertEqual(status["engineers_assessed"], 25)
        self.assertEqual(status["qa"]["automation"]["status"], "PASS")
        self.assertEqual(status["qa"]["manual"]["status"], "PASS")

    def test_start_task_rejects_preselected_subset(self):
        with self.assertRaises(ValueError):
            server.start_task("IS-UNIT-002", "Implement a frontend component", ["Frontend Engineer"])

    def test_engineer_can_report_not_applicable_for_its_domain(self):
        server.start_task("IS-UNIT-003", "Add a simple navigation button")
        decisions = {"Blockchain Engineer": "NOT_APPLICABLE"}
        self.assess_all("IS-UNIT-003", decisions)
        result = server.submit_engineer_report(
            "IS-UNIT-003", "Blockchain Engineer", "NOT_APPLICABLE", "", [], "NOT_RUN", [], [], [],
            domain_scope={"assigned_domain": "Blockchain Engineer",
                          "in_scope_deliverables": ["Task applicability review"],
                          "out_of_scope_domains": ["Frontend Engineer"],
                          "cross_domain_changes": [], "scope_violation": False},
            rationale="No blockchain deliverable is justified for a simple navigation button.",
        )
        self.assertEqual(result["report"]["status"], "NOT_APPLICABLE")

    def test_unselected_subset_is_rejected_before_task_creation(self):
        with self.assertRaises(ValueError):
            server.start_task("IS-UNIT-004", "Implement a frontend component", ["Frontend Engineer"])

    def test_new_assessment_invalidates_previous_execution_clearance(self):
        server.start_task("IS-CLEARANCE-STALE-001", "Implement a navigation button")
        self.assess_all("IS-CLEARANCE-STALE-001")
        self.clear_for("IS-CLEARANCE-STALE-001", "Frontend Engineer", "Frontend/button.tsx")
        server.record_agent_activity(
            "IS-CLEARANCE-STALE-001", "assessment", "Frontend Engineer", "PASS",
            "Frontend Engineer refreshed its plan",
            __import__("json").dumps({
                "decision": "APPLICABLE", "findings": ["reassessed"], "risks": [],
                "missing_requirements": [], "improvement_proposals": [],
                "technical_plan": ["Updated frontend plan"],
                "planned_files": ["Frontend/button.tsx"], "execution_dependencies": [],
            }),
        )
        with self.assertRaises(PermissionError):
            server.claim_task_file("IS-CLEARANCE-STALE-001", "Frontend/button.tsx",
                                   "Frontend Engineer", "old clearance must be invalid")

    def test_file_claim_prevents_concurrent_cross_engineer_writes(self):
        server.start_task("IS-FILE-001", "Implement a navigation button")
        self.assess_all("IS-FILE-001")
        self.clear_for("IS-FILE-001", "Frontend Engineer", "Frontend/button.tsx")
        self.clear_for("IS-FILE-001", "UI-UX Engineer", "Frontend/button.tsx")
        first = server.claim_task_file("IS-FILE-001", "Frontend/button.tsx",
                                       "Frontend Engineer", "Own button component")
        self.assertTrue(first["claimed"])
        second = server.claim_task_file("IS-FILE-001", "Frontend/button.tsx",
                                        "UI-UX Engineer", "Adjust button animation")
        self.assertFalse(second["claimed"])
        self.assertEqual(second["owner"]["engineer"], "Frontend Engineer")
        with self.assertRaises(ValueError):
            server.release_task_file("IS-FILE-001", "Frontend/button.tsx", "UI-UX Engineer")
        released = server.release_task_file("IS-FILE-001", "Frontend/button.tsx",
                                            "Frontend Engineer")
        self.assertTrue(released["released"])

    def test_qa_engineers_can_record_initial_activation_response(self):
        server.start_task("IS-QA-ACT-001", "Implement a navigation button")
        activation = server.record_agent_activity(
            "IS-QA-ACT-001", "activation", "QA Testing Engineer", "PASS",
            "QA Testing Engineer activated and acknowledged the task",
            "Role-specific activation response received",
        )
        self.assertTrue(activation["recorded"])
        result = server.record_agent_activity(
            "IS-QA-ACT-001", "assessment", "QA Testing Engineer", "PASS",
            "QA role assessed; final manual verification will follow implementation",
            __import__("json").dumps({"decision": "APPLICABLE", "findings": ["QA scope reviewed"], "risks": [], "missing_requirements": [], "improvement_proposals": []}),
        )
        self.assertTrue(result["recorded"])
        self.assertEqual(result["selected_engineers_required"], 23)

    def test_mcp_server_does_not_expose_report_file_generator(self):
        self.assertFalse(hasattr(server, "generate_task_final_report"))
        self.assertNotIn("generate_task_final_report", server.get_system_capabilities()["available_tools"])
        self.assertEqual(len(server.ENGINEER_NAMES), 25)

    def test_autonomous_contract_uses_one_engine_and_no_agent_adapter(self):
        contract = server.autonomous_workflow_contract()
        self.assertEqual(contract["status"], "GATEWAY_METADATA")
        self.assertEqual(contract["orchestration_owner"], "Intelligent Brain")
        self.assertFalse(contract["workflow_policy_embedded"])
        self.assertIn("record_engineer_activation", server.get_system_capabilities()["available_tools"])
        self.assertIn("tool_manager_cleanup_audit", contract["required_mcp_sequence"])
        self.assertIn("launch_project_application", server.get_system_capabilities()["available_tools"])
        self.assertIn("install_python_packages", server.get_system_capabilities()["available_tools"])
        self.assertIn("record_engineer_activation", server.get_system_capabilities()["available_tools"])
        self.assertIn("tool_manager_cleanup_audit", server.get_system_capabilities()["available_tools"])
        self.assertIn("tool_manager_cleanup_plan", server.get_system_capabilities()["available_tools"])

    def test_readiness_tool_returns_evidence_without_declaring_ready(self):
        report = server.get_readiness_report()
        self.assertNotIn("development_ready", report)
        self.assertEqual(report["engineer_profiles_required"], 25)

    def test_engineer_report_requires_exclusive_domain_scope(self):
        server.start_task("IS-SCOPE-001", "Backend task")
        self.assess_all("IS-SCOPE-001", {"Backend Engineer": "NOT_APPLICABLE"})
        with self.assertRaises(ValueError):
            server.submit_engineer_report(
                "IS-SCOPE-001", "Backend Engineer", "NO_CHANGE", "", [], "NOT_RUN", [], [], [],
                domain_scope={"assigned_domain": "Backend Engineer", "in_scope_deliverables": ["Backend API"],
                              "out_of_scope_domains": ["Performance Engineer"],
                              "cross_domain_changes": ["Performance optimization"], "scope_violation": False},
                rationale="No change needed",
            )
        result = server.submit_engineer_report(
            "IS-SCOPE-001", "Backend Engineer", "NOT_APPLICABLE", "", [], "NOT_RUN", [], [], [],
            domain_scope={"assigned_domain": "Backend Engineer", "in_scope_deliverables": ["Backend API"],
                          "out_of_scope_domains": ["Performance Engineer"],
                          "cross_domain_changes": [], "scope_violation": False},
            rationale="No backend change required",
        )
        self.assertEqual(result["report"]["domain_scope"]["cross_domain_changes"], [])

    def test_readiness_exposes_individual_engineer_activation_evidence(self):
        self.assertTrue(hasattr(server, "record_engineer_activation"))
        self.assertIn("record_engineer_activation", server.get_system_capabilities()["available_tools"])
        result = server.record_engineer_activation("Architecture Engineer", "verify-001",
            "ACTIVATED",
            {"domain": "Architecture Engineer", "inspected_paths": ["."],
             "existing_assets": ["Project folders"], "missing_items": ["Architecture implementation"]},
            ["No architecture implementation exists; folders inspected and reported."],
            ["read profile", "activate role", "inspect architecture domain read-only", "report findings", "confirm no project changes"],
            [{"name": "profile_read", "result": "PASS", "evidence": "Instruction loaded"},
             {"name": "activation", "result": "PASS", "evidence": "Role self-check response received"},
             {"name": "domain_inspection", "result": "PASS", "evidence": "Read-only architecture inventory recorded"},
             {"name": "findings_reported", "result": "PASS", "evidence": "Existing and missing assets reported"},
             {"name": "no_project_changes", "result": "PASS", "evidence": "Workspace status unchanged"}])
        self.assertEqual(result["status"], "PASS")
        profile_text = server.get_engineer_instructions("Architecture Engineer")
        self.assertIn("Architecture Engineer", profile_text)
        self.assertIn("architecture", profile_text.casefold())
        self.assertNotIn("Initial Follow AGENTS.md activation", profile_text)
        self.assertEqual(self.session["engineer_checks"]["Architecture Engineer"]["status"], "PASS")
        import json
        stored = json.loads(self.session["engineer_checks"]["Architecture Engineer"]["evidence"])
        self.assertEqual(stored["activation_status"], "ACTIVATED")
        self.assertIn("Architecture implementation", stored["inspection"]["missing_items"])
        self.assertTrue(stored["findings"])


    def test_parallel_readiness_reports_are_all_retained(self):
        from concurrent.futures import ThreadPoolExecutor

        def submit(role):
            return server.record_engineer_activation(
                role, f"parallel-{role}", "ACTIVATED",
                {"domain": role, "inspected_paths": ["."],
                 "existing_assets": ["Project folders"], "missing_items": ["Domain implementation"]},
                [f"{role}: inspected its domain and recorded current/missing assets."],
                ["load own profile", "inspect own domain read-only", "report findings"],
                [{"name": "profile_read", "result": "PASS", "evidence": "Profile loaded"},
                 {"name": "activation", "result": "PASS", "evidence": "Engineer activated"},
                 {"name": "domain_inspection", "result": "PASS", "evidence": "Domain inspected"},
                 {"name": "findings_reported", "result": "PASS", "evidence": "Findings recorded"},
                 {"name": "no_project_changes", "result": "PASS", "evidence": "No project files changed"}])

        with ThreadPoolExecutor(max_workers=25) as pool:
            results = list(pool.map(submit, server.ENGINEER_NAMES))

        self.assertEqual(len(results), 25)
        self.assertEqual(len(self.session["engineer_checks"]), 25)
        self.assertEqual(
            set(self.session["engineer_checks"]),
            set(server.ENGINEER_NAMES),
        )




class RuntimeCheckHistoryTests(unittest.TestCase):
    def setUp(self):
        self.session = server._empty_session()
        self.session_patch = patch.object(server, "SESSION", self.session)
        self.session_patch.start()
        self.save_patch = patch.object(server, "_save_session")
        self.save_patch.start()
        server.verify_agent_connection("runtime-history-test")

    def tearDown(self):
        self.save_patch.stop()
        self.session_patch.stop()

    def test_runtime_check_attempts_are_persisted_without_retry_limit(self):
        first = server.record_runtime_check("qa_automation", "FAIL", "first failure output")
        second = server.record_runtime_check("qa_automation", "FAIL", "revised failure output")
        self.assertEqual(first["attempt_number"], 1)
        self.assertEqual(second["attempt_number"], 2)
        self.assertEqual(second["total_attempts"], 2)
        self.assertEqual(self.session["runtime_check_attempts"]["qa_automation"], 2)
        self.assertEqual(len(self.session["runtime_check_history"]["qa_automation"]), 2)
        self.assertEqual(self.session["runtime_checks"]["qa_automation"]["evidence"], "revised failure output")
        self.assertNotIn("development_ready", self.session)


if __name__ == "__main__":
    unittest.main()
