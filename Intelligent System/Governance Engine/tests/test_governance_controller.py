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
                    "summary": "Backend work completed",
                    "evidence": "artifact://backend-handoff",
                }
            },
            "required_gates": {
                "tests": True,
                "manual_qa": True,
                "automated_qa": True,
                "acceptance": True,
            },
            "verifications": {
                "tests": {"status": "PASS", "summary": "Tests passed", "evidence": "artifact://tests"},
                "manual_qa": {"status": "PASS", "summary": "Manual QA passed", "evidence": "artifact://qa"},
                "automated_qa": {"status": "PASS", "summary": "Automated QA passed", "evidence": "artifact://automation"},
                "acceptance": {"status": "PASS", "summary": "Acceptance passed", "evidence": "artifact://acceptance"},
            },
            "defects": [],
        }

    def test_complete_evidence_passes(self):
        result = evaluate_completion(
            self.valid_task(),
            acceptance_met=True,
            acceptance_evidence="artifact://acceptance",
            final_summary="Implemented and verified",
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["blockers"], [])

    def test_same_session_handoff_does_not_require_provider_subagent_id(self):
        task = self.valid_task()
        task["engineer_handoffs"]["Backend Engineer"]["execution_mode"] = "same_session"
        task["engineer_handoffs"]["Backend Engineer"]["session_id"] = ""
        result = evaluate_completion(
            task, acceptance_met=True, acceptance_evidence="artifact://acceptance", final_summary="Done"
        )
        self.assertEqual(result["status"], "PASS")
        self.assertNotIn("provider_session_id_missing:Backend Engineer", result["blockers"])

    def test_missing_provider_session_blocks(self):
        task = self.valid_task()
        task["engineer_handoffs"]["Backend Engineer"]["session_id"] = ""
        result = evaluate_completion(
            task, acceptance_met=True, acceptance_evidence="artifact://acceptance", final_summary="Done"
        )
        self.assertIn("provider_session_id_missing:Backend Engineer", result["blockers"])

    def test_missing_required_qa_blocks(self):
        task = self.valid_task()
        task["verifications"].pop("manual_qa")
        result = evaluate_completion(
            task, acceptance_met=True, acceptance_evidence="artifact://acceptance", final_summary="Done"
        )
        self.assertIn("required_gate_not_satisfied:manual_qa:NOT RECORDED", result["blockers"])

    def test_not_applicable_requires_reason(self):
        task = self.valid_task()
        task["verifications"]["manual_qa"] = {"status": "NOT APPLICABLE", "summary": ""}
        result = evaluate_completion(
            task, acceptance_met=True, acceptance_evidence="artifact://acceptance", final_summary="Done"
        )
        self.assertIn("not_applicable_reason_missing:manual_qa", result["blockers"])

    def test_acceptance_must_be_met(self):
        result = evaluate_completion(
            self.valid_task(), acceptance_met=False, acceptance_evidence="", final_summary="Done"
        )
        self.assertIn("acceptance_criteria_not_met", result["blockers"])
        self.assertIn("acceptance_evidence_missing", result["blockers"])

    def test_unresolved_defect_blocks_completion(self):
        task = self.valid_task()
        task["defects"] = [{"defect_id": "D-1", "status": "OPEN"}]
        result = evaluate_completion(
            task, acceptance_met=True, acceptance_evidence="artifact://acceptance", final_summary="Done"
        )
        self.assertIn("unresolved_defect:D-1", result["blockers"])

    def test_resolved_defect_requires_all_retest_evidence(self):
        task = self.valid_task()
        task["defects"] = [{"defect_id": "D-2", "status": "RESOLVED", "fix_evidence": "fix"}]
        result = evaluate_completion(
            task, acceptance_met=True, acceptance_evidence="artifact://acceptance", final_summary="Done"
        )
        self.assertIn("defect_manual_retest_evidence_missing:D-2", result["blockers"])
        self.assertIn("defect_automated_retest_evidence_missing:D-2", result["blockers"])


if __name__ == "__main__":
    unittest.main()
