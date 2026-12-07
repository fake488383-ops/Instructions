import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from governance_controller import evaluate_completion


class GovernanceCompletionTests(unittest.TestCase):
    def valid_task(self):
        return {
            "selected_engineers": ["Backend Engineer"],
            "engineer_handoffs": {
                "Backend Engineer": {
                    "status": "PASS",
                    "session_id": "provider-session-123",
                    "evidence": "artifact://backend-handoff",
                }
            },
            "required_gates": {"tests": True, "manual_qa": True},
            "verifications": {
                "tests": {"status": "PASS", "summary": "Tests passed", "evidence": "artifact://tests"},
                "manual_qa": {"status": "PASS", "summary": "Manual QA passed", "evidence": "artifact://qa"},
            },
        }

    def test_complete_evidence_passes(self):
        result = evaluate_completion(
            self.valid_task(), acceptance_met=True, final_summary="Implemented and verified"
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["blockers"], [])

    def test_missing_provider_session_blocks(self):
        task = self.valid_task()
        task["engineer_handoffs"]["Backend Engineer"]["session_id"] = ""
        result = evaluate_completion(task, acceptance_met=True, final_summary="Done")
        self.assertIn("provider_session_id_missing:Backend Engineer", result["blockers"])

    def test_missing_required_qa_blocks(self):
        task = self.valid_task()
        task["verifications"].pop("manual_qa")
        result = evaluate_completion(task, acceptance_met=True, final_summary="Done")
        self.assertIn("required_gate_not_satisfied:manual_qa:NOT RECORDED", result["blockers"])

    def test_not_applicable_requires_reason(self):
        task = self.valid_task()
        task["verifications"]["manual_qa"] = {"status": "NOT APPLICABLE", "summary": ""}
        result = evaluate_completion(task, acceptance_met=True, final_summary="Done")
        self.assertIn("not_applicable_reason_missing:manual_qa", result["blockers"])

    def test_acceptance_must_be_met(self):
        result = evaluate_completion(
            self.valid_task(), acceptance_met=False, final_summary="Done"
        )
        self.assertIn("acceptance_criteria_not_met", result["blockers"])


if __name__ == "__main__":
    unittest.main()
