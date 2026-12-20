"""Regression tests for the Autonomous Self-Evolution Engine."""
import sys
import unittest
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME))
from SelfEvolution import analyze_signal, create_evolution_proposal, evaluate_promotion, record_verified_learning


class SelfEvolutionTests(unittest.TestCase):
    def setUp(self):
        self.finding = analyze_signal({"source": "qa", "observation": "Repeated test failure",
                                      "evidence": ["pytest exit code 1"], "verified": True})
        self.proposal = {"problem": "Repeated test failure",
                         "root_cause_evidence": ["failing assertion and trace"],
                         "proposed_change": "Correct the verified defect",
                         "affected_files": ["Intelligent Agent/Intelligent Brain/Runtime/example.py"],
                         "verification_plan": ["targeted test", "regression suite", "independent QA"],
                         "rollback_plan": "Restore the recorded pre-change revision"}

    def test_unverified_signal_is_not_learning(self):
        signal = analyze_signal({"source": "user", "observation": "Possible issue",
                                 "evidence": ["reported symptom"], "verified": False})
        self.assertFalse(signal["learning_eligible"])

    def test_proposal_requires_complete_scope_and_rollback(self):
        with self.assertRaises(ValueError):
            create_evolution_proposal(self.finding, {"problem": "x"})

    def test_protected_files_are_rejected(self):
        result = create_evolution_proposal(self.finding, dict(self.proposal, affected_files=["AGENTS.md"]))
        self.assertEqual(result["status"], "REJECTED_PROTECTED_SCOPE")

    def test_path_traversal_and_nested_agents_file_are_rejected(self):
        traversal = create_evolution_proposal(
            self.finding,
            dict(self.proposal, affected_files=["safe/../../AGENTS.md"]),
        )
        nested = create_evolution_proposal(
            self.finding,
            dict(self.proposal, affected_files=["project/config/AGENTS.md"]),
        )
        self.assertEqual(traversal["status"], "REJECTED_PROTECTED_SCOPE")
        self.assertEqual(nested["status"], "REJECTED_PROTECTED_SCOPE")

    def test_promotion_requires_all_evidence(self):
        proposal = create_evolution_proposal(self.finding, self.proposal)
        result = evaluate_promotion(proposal, {"change_scope_verified": True})
        self.assertEqual(result["status"], "PROMOTION_BLOCKED")
        self.assertIn("qa_testing", result["missing_evidence"])

    def test_promotion_and_verified_learning(self):
        proposal = create_evolution_proposal(self.finding, self.proposal)
        evidence = {"change_scope_verified": True,
                    "tests": {"status": "PASS", "evidence": ["exit 0"]},
                    "qa_automation": {"status": "PASS", "evidence": ["report A"]},
                    "qa_testing": {"status": "PASS", "evidence": ["report B"]},
                    "rollback_reference": "commit:abc123",
                    "before_after_evidence": ["diff captured"]}
        result = evaluate_promotion(proposal, evidence)
        self.assertEqual(result["status"], "PROMOTION_APPROVED")
        self.assertEqual(record_verified_learning(result, "Verified fix pattern")["status"],
                         "VERIFIED_LEARNING_RECORDED")

    def test_failed_qa_prevents_promotion(self):
        proposal = create_evolution_proposal(self.finding, self.proposal)
        evidence = {"change_scope_verified": True,
                    "tests": {"status": "PASS", "evidence": ["exit 0"]},
                    "qa_automation": {"status": "PASS", "evidence": ["report A"]},
                    "qa_testing": {"status": "FAIL", "evidence": ["regression found"]},
                    "rollback_reference": "commit:abc123",
                    "before_after_evidence": ["diff captured"]}
        self.assertEqual(evaluate_promotion(proposal, evidence)["status"], "PROMOTION_BLOCKED")


if __name__ == "__main__":
    unittest.main()
