"""Regression tests for the Intelligent Agent cohort orchestrator."""
import importlib.util
import unittest
import tempfile
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "Runtime" / "Orchestrator.py"
SPEC = importlib.util.spec_from_file_location("intelligent_agent_orchestrator", MODULE)
orchestrator = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(orchestrator)


class OrchestratorTests(unittest.TestCase):
    def _reports(self):
        reports = []
        for role in orchestrator.ENGINEERS:
            index = len(reports)
            reports.append({
                "task_id": "task-1",
                "execution_id": f"exec-{index}",
                "dispatch_method": "native_task_subagent",
                "engineer": role,
                "decision": "IMPLEMENT" if role == "Backend Engineer" else "NO_ACTION_REQUIRED",
                "summary": f"{role} reviewed the task.",
                "evidence": f"{role} domain inspection evidence.",
            })
        return reports

    def _preflight(self):
        return {
            "Backend Engineer": {
                "status": "READY",
                "capabilities": {"api_design": "AVAILABLE"},
                "permission_scopes": {"workspace.write": "AVAILABLE"},
                "domain_permissions": {"write_backend": "AVAILABLE"},
                "host_tools": {"python": "AVAILABLE"},
                "required_manifest": {
                    "capabilities": ["api_design"],
                    "permission_scopes": ["workspace.write"],
                    "domain_permissions": ["write_backend"],
                    "host_tools": ["python"],
                },
            }
        }

    def _verifier(self, receipt):
        return bool(receipt.get("worker_id") and receipt.get("execution_id"))

    def test_prepare_creates_native_parallel_cohort_without_provider_adapter(self):
        evidence = {
            "client": "Test IDE", "version": "1.0", "dispatch_method": "parallel_subagent",
            "independent_workers": 25, "verified": True, "probe_id": "probe-1",
            "verified_by": "host-probe", "evidence_ref": "probe-log:1",
            "observed_at": "2026-12-19T10:00:00+00:00",
        }
        ready_without_probe = orchestrator.prepare_assessment_cohort(
            "task-1", "Implement feature", parallel_subagents_available=True,
        )
        self.assertEqual(ready_without_probe["status"], "READY_TO_DISPATCH")
        ready = orchestrator.prepare_assessment_cohort(
            "task-1", "Implement feature", parallel_subagents_available=True,
            parallel_capability_evidence=evidence,
        )
        self.assertEqual(ready["status"], "READY_TO_DISPATCH")
        self.assertEqual(ready["dispatch_mode"], "ONE_PARALLEL_25_ENGINEER_COHORT")
        self.assertEqual(len(ready["members"]), 25)
        self.assertFalse(ready["implementation_allowed"])
        for member in ready["members"]:
            task_args = member["native_task_tool"]["arguments"]
            self.assertEqual(member["native_task_tool"]["tool"], "task")
            self.assertEqual(task_args["subagent_type"], "general")
            self.assertTrue(task_args["description"])
            self.assertIn(member["engineer"], task_args["prompt"])
            self.assertTrue(task_args["background"])
            self.assertIn(member["instruction_path"], task_args["prompt"])
            self.assertIn("unique execution_id", task_args["prompt"])
            self.assertIn("Assessment phase only", task_args["prompt"])

    def test_follow_agents_readiness_prompt_matches_engine_activation_schema(self):
        result = orchestrator.prepare_assessment_cohort(
            "readiness-1", "Follow AGENTS.md readiness verification",
            parallel_subagents_available=True,
        )
        self.assertEqual(result["status"], "READY_TO_DISPATCH")
        self.assertEqual(len(result["members"]), 25)
        for member in result["members"]:
            prompt = member["native_task_tool"]["arguments"]["prompt"]
            for field in ("activation", "implementation_status", "domain_readiness",
                          "domain_test_status", "domain_state", "actions", "checks"):
                self.assertIn(field, prompt)
            self.assertIn("string containing valid JSON", prompt)

    def test_missing_parallel_subagent_capability_blocks_instead_of_serializing(self):
        result = orchestrator.prepare_assessment_cohort(
            "task-1", "Implement feature", parallel_subagents_available=False
        )
        self.assertEqual(result["status"], "BLOCKED")
        self.assertFalse(result["implementation_allowed"])

    def test_explicitly_unavailable_parallel_subagents_blocks(self):
        result = orchestrator.prepare_assessment_cohort(
            "task-1", "Implement feature", parallel_subagents_available=False
        )
        self.assertEqual(result["status"], "BLOCKED")

    def test_parallel_capability_evidence_requires_capacity_for_25_workers(self):
        evidence = {
            "client": "IDE", "version": "1", "dispatch_method": "subagents",
            "independent_workers": 24, "verified": True, "probe_id": "p",
            "verified_by": "host", "evidence_ref": "probe", "observed_at": "2026-12-19T10:00:00+00:00",
        }
        self.assertFalse(orchestrator.validate_parallel_capability_evidence(evidence)[0])

    def test_domain_preflight_distinguishes_skill_tool_and_permission_gaps(self):
        result = orchestrator.evaluate_domain_preflight(
            required_capabilities=["verified_skill", "missing_skill"],
            capability_registry={"domain_capabilities": {
                "discovered_capabilities": [{"name": "verified_skill", "status": "VERIFIED"}],
                "starter_capability_categories": {},
            }},
            required_scopes=["workspace.read", "production.write"],
            granted_scopes=["workspace.read"],
            required_tools=["python", "missing-cli"],
            available_tools=["python"],
        )
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["capabilities"]["verified_skill"], "AVAILABLE")
        self.assertEqual(result["host_tools"]["missing-cli"], "MISSING")
        self.assertEqual(result["permission_scopes"]["production.write"], "BLOCKED")

    def test_execution_context_returns_task_derived_preflight_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            store_path = Path(directory) / "lessons.json"
            orchestrator.record_engineer_experience(
                task_id="task-old", engineer="Backend Engineer", domain="Backend",
                lesson="Reuse the established API client.", evidence_ref="test-log:17",
                store_path=store_path,
            )
            context = orchestrator.prepare_engineer_execution_context(
                "Backend Engineer", required_capabilities=["api_design"],
                capability_registry={"domain_capabilities": {
                    "discovered_capabilities": [{"name": "api_design", "status": "VERIFIED"}],
                    "starter_capability_categories": {},
                }},
                required_scopes=["workspace.write"], granted_scopes=["workspace.write"],
                required_tools=["python"], available_tools=["python"],
                required_actions=["write_backend"], declared_permissions=["write_backend"],
                domain="Backend", store_path=store_path,
            )
            self.assertEqual(len(context["validated_lessons"]), 1)
            self.assertEqual(context["required_manifest"]["capabilities"], ["api_design"])
            self.assertEqual(context["preflight"]["status"], "READY")
            self.assertTrue(context["execution_allowed"])

    def test_all_25_actual_subagent_reports_select_only_implement_domain_owner(self):
        result = orchestrator.validate_assessment_cohort(
            "task-1", self._reports(), self._preflight(),
            dispatch_receipt_verifier=self._verifier,
        )
        self.assertEqual(result["status"], "READY_FOR_IMPLEMENTATION_ASSIGNMENT")
        self.assertEqual(result["assessment_count"], 25)
        self.assertEqual(result["implementation_owners"], ["Backend Engineer"])

    def test_native_task_results_do_not_require_unavailable_receipt_metadata(self):
        result = orchestrator.validate_assessment_cohort("task-1", self._reports(), self._preflight())
        self.assertEqual(result["status"], "READY_FOR_IMPLEMENTATION_ASSIGNMENT")
        self.assertTrue(result["implementation_allowed"])

    def test_implementation_waits_for_domain_preflight(self):
        result = orchestrator.validate_assessment_cohort(
            "task-1", self._reports(), dispatch_receipt_verifier=self._verifier
        )
        self.assertEqual(result["status"], "PREFLIGHT_REQUIRED")
        self.assertFalse(result["implementation_allowed"])

    def test_execution_ids_must_be_unique(self):
        reports = self._reports()
        reports[1]["execution_id"] = reports[0]["execution_id"]
        result = orchestrator.validate_assessment_cohort(
            "task-1", reports, self._preflight(),
            dispatch_receipt_verifier=self._verifier,
        )
        self.assertFalse(result["implementation_allowed"])
        self.assertTrue(result["invalid_assessments"])

    def test_missing_report_blocks_implementation(self):
        result = orchestrator.validate_assessment_cohort(
            "task-1", self._reports()[:-1], self._preflight(),
            dispatch_receipt_verifier=self._verifier,
        )
        self.assertEqual(result["status"], "WAITING_FOR_ASSESSMENTS")
        self.assertFalse(result["implementation_allowed"])
        self.assertEqual(result["missing_assessments"], ["QA Testing Engineer"])

    def test_blocked_assessment_blocks_implementation(self):
        reports = self._reports()
        reports[3]["decision"] = "BLOCKED"
        result = orchestrator.validate_assessment_cohort(
            "task-1", reports, self._preflight(),
            dispatch_receipt_verifier=self._verifier,
        )
        self.assertEqual(result["status"], "ASSESSMENT_BLOCKED")
        self.assertEqual(result["implementation_owners"], [])

    def test_qa_roles_never_become_product_implementation_owners(self):
        reports = self._reports()
        reports[-2]["decision"] = "IMPLEMENT"
        reports[-1]["decision"] = "IMPLEMENT"
        result = orchestrator.validate_assessment_cohort(
            "task-1", reports, self._preflight(),
            dispatch_receipt_verifier=self._verifier,
        )
        self.assertEqual(result["status"], "READY_FOR_IMPLEMENTATION_ASSIGNMENT")
        self.assertEqual(result["implementation_owners"], ["Backend Engineer"])

    def test_qa_findings_route_only_to_evidenced_domain_owners(self):
        result = orchestrator.route_qa_findings([
            {"responsible_engineer": "Backend Engineer", "summary": "Fix API defect", "evidence": "Failing assertion"},
            {"responsible_engineer": "Unknown Engineer", "summary": "Unowned issue", "evidence": "Log"},
        ])
        self.assertEqual(result["repair_assignments"][0]["engineer"], "Backend Engineer")
        self.assertEqual(len(result["unresolved_findings"]), 1)

    def test_final_report_payload_contains_all_25_and_separate_contributors(self):
        validation = orchestrator.validate_assessment_cohort(
            "task-1", self._reports(), self._preflight(),
            dispatch_receipt_verifier=self._verifier,
        )
        payload = orchestrator.build_final_report_payload(
            "task-1", "Implement feature", validation,
            [{"engineer": "Backend Engineer", "status": "PASS"}], {},
        )
        self.assertEqual(len(payload["assessments"]), 25)
        self.assertEqual(payload["implementation_contributors"], ["Backend Engineer"])


if __name__ == "__main__":
    unittest.main()
