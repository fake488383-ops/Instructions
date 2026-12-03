"""Smoke tests for the provider-neutral engine contract."""
import unittest
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Engine.engine import GovernanceEngine
from Agent.session_evidence import validate_session_evidence
from Verification.gate import evaluate_run

class EngineContractTests(unittest.TestCase):
    def test_new_run_starts_unverified(self):
        run = GovernanceEngine().new_run("smoke-1")
        self.assertEqual(run["status"], "NOT VERIFIED")
        self.assertTrue(run["run_id"])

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
            "checks": [{"check_id": "t1", "required": True, "status": "PASS"}],
            "engineer_sessions": [],
            "required_engineer_roles": ["QA Testing Engineer"],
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

    def test_failed_required_check_fails_gate(self):
        decision = evaluate_run({"checks": [{"check_id": "t1", "required": True, "status": "FAIL"}],
                                 "engineer_sessions": [], "limitations": []}, {})
        self.assertEqual(decision["status"], "FAIL")

if __name__ == "__main__":
    unittest.main()
