"""Smoke tests for the provider-neutral engine contract."""
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Engine.engine import GovernanceEngine
from Agent.session_evidence import validate_session_evidence
from Verification.gate import evaluate_run
from Agent.adapter_protocol import AgentExecutionAdapter, OptionalAgentExecutionControls


class EngineContractTests(unittest.TestCase):
    def test_adapter_protocol_matches_required_and_optional_contracts(self):
        required = {
            "discover_runtime", "report_runtime_version",
            "report_supported_agent_dispatch", "dispatch_real_agent_session",
            "retrieve_session_status", "retrieve_session_output",
        }
        optional = {
            "cancel_session", "send_session_message", "resume_session",
            "subscribe_session_events", "claim_workspace_paths",
            "release_workspace_paths",
        }
        self.assertTrue(required.issubset(set(AgentExecutionAdapter.__annotations__) | set(dir(AgentExecutionAdapter))))
        self.assertTrue(optional.issubset(set(dir(OptionalAgentExecutionControls))))

    def test_new_run_starts_unverified(self):
        run = GovernanceEngine().new_run("smoke-1")
        self.assertEqual(run["status"], "NOT VERIFIED")
        self.assertTrue(run["run_id"])

    def test_engine_selects_from_canonical_engineer_profiles(self):
        result = GovernanceEngine().select_engineers({
            "title": "Implement REST API backend integration",
            "change_signals": ["api", "backend", "integration"]
        })
        self.assertEqual(result["dispatch_status"], "NOT DISPATCHED")
        self.assertTrue(result["selected_engineers"])
        self.assertGreaterEqual(len(result["selected_engineers"]), 1)
        self.assertEqual(result["candidate_count"], len(result["selected_engineers"]))

    def test_parent_summary_is_not_session_evidence(self):
        valid, issues = validate_session_evidence({
            "role_id": "Backend Engineer", "work_item_id": "w1",
            "runtime_session_id": "session-123", "dispatch_state": "COMPLETED",
            "retrieved_output": "summary", "parent_summary_only": True
        })
        self.assertFalse(valid)
        self.assertTrue(issues)

    def test_required_engineer_role_without_session_prevents_pass(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "PASS",
             "command_or_test_id": "unit:test_t1",
             "started_at": "2026-12-05T10:00:00Z",
             "finished_at": "2026-12-05T10:00:01Z",
             "exit_status": 0,
             "stdout_or_artifact_reference": "artifact://test-t1"}],
            "engineer_sessions": [],
            "required_engineer_roles": ["QA Testing Engineer"],
            "limitations": []
        }, {})
        self.assertEqual(decision["status"], "NOT VERIFIED")

    def test_failed_session_does_not_satisfy_required_engineer(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "PASS",
             "command_or_test_id": "unit:test_t1",
             "started_at": "2026-12-05T10:00:00Z",
             "finished_at": "2026-12-05T10:00:01Z",
             "exit_status": 0,
             "stdout_or_artifact_reference": "artifact://test-t1"}],
            "engineer_sessions": [{"evidence_valid": True, "role_id": "Backend Engineer", "runtime_session_id": "s1", "dispatch_state": "FAILED"}],
            "required_engineer_roles": ["Backend Engineer"],
            "limitations": []
        }, {})
        self.assertEqual(decision["status"], "NOT VERIFIED")

    def test_duplicate_session_ids_do_not_prove_independent_execution(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "PASS",
             "command_or_test_id": "unit:test_t1",
             "started_at": "2026-12-05T10:00:00Z",
             "finished_at": "2026-12-05T10:00:01Z",
             "exit_status": 0,
             "stdout_or_artifact_reference": "artifact://test-t1"}],
            "engineer_sessions": [
                {"evidence_valid": True, "role_id": "Backend Engineer", "runtime_session_id": "same", "dispatch_state": "COMPLETED"},
                {"evidence_valid": True, "role_id": "QA Testing Engineer", "runtime_session_id": "same", "dispatch_state": "COMPLETED"}
            ],
            "required_engineer_roles": ["Backend Engineer", "QA Testing Engineer"],
            "limitations": []
        }, {})
        self.assertEqual(decision["status"], "NOT VERIFIED")

    def test_not_applicable_is_a_supported_final_status(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "NOT APPLICABLE"}],
            "engineer_sessions": [],
            "limitations": []
        }, {})
        self.assertEqual(decision["status"], "NOT APPLICABLE")

    def test_required_pass_check_without_execution_evidence_is_not_verified(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "PASS"}],
            "engineer_sessions": [], "limitations": []
        }, {"policies": {"require_structured_test_evidence": True}})
        self.assertEqual(decision["status"], "NOT VERIFIED")

    def test_acceptance_criteria_require_traceable_verification(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "NOT APPLICABLE"}],
            "engineer_sessions": [], "limitations": [],
            "acceptance_criteria": [{"criterion_id": "AC-1", "description": "Feature works"}],
            "verification_evidence": []
        }, {"policies": {"require_acceptance_criterion_traceability": True}})
        self.assertEqual(decision["status"], "NOT VERIFIED")

    def test_failed_required_check_fails_gate(self):
        decision = evaluate_run({"checks": [{"check_id": "t1", "required": True, "status": "FAIL"}],
                                 "engineer_sessions": [], "limitations": []}, {})
        self.assertEqual(decision["status"], "FAIL")

    def test_unresolved_critical_defect_fails_gate(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "PASS",
             "command_or_test_id": "unit:test_t1",
             "started_at": "2026-12-05T10:00:00Z",
             "finished_at": "2026-12-05T10:00:01Z",
             "exit_status": 0,
             "stdout_or_artifact_reference": "artifact://test-t1"}],
            "engineer_sessions": [], "limitations": [],
            "defects": [{"severity": "CRITICAL", "status": "OPEN"}]
        }, {})
        self.assertEqual(decision["status"], "FAIL")

    def test_resolved_high_defect_does_not_block_pass(self):
        decision = evaluate_run({
            "checks": [{"check_id": "t1", "required": True, "status": "PASS",
             "command_or_test_id": "unit:test_t1",
             "started_at": "2026-12-05T10:00:00Z",
             "finished_at": "2026-12-05T10:00:01Z",
             "exit_status": 0,
             "stdout_or_artifact_reference": "artifact://test-t1"}],
            "engineer_sessions": [], "limitations": [],
            "defects": [{"severity": "HIGH", "status": "CLOSED"}]
        }, {"policies": {"require_runtime_session_id": False}})
        self.assertEqual(decision["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
