import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2]))
sys.path.insert(0, str(HERE.parents[2] / "QA Testing Engineer"))
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
import unittest
from defect_lifecycle import create_defect, transition_defect

class DefectLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.defect = create_defect({"title": "Frontend button defect", "description": "Button click does not open the view"})

    def test_initial_triage_is_recorded(self):
        self.assertEqual(self.defect["status"], "TRIAGED_PENDING_OWNER_ACCEPTANCE")
        self.assertEqual(len(self.defect["history"]), 1)

    def test_assignment_requires_owner(self):
        with self.assertRaises(ValueError):
            transition_defect(self.defect, "ASSIGNED", actor="Orchestrator")
        assigned = transition_defect(self.defect, "ASSIGNED", actor="Orchestrator", owner="Frontend Engineer")
        self.assertEqual(assigned["owner"], "Frontend Engineer")

    def test_cannot_close_without_pass_retest(self):
        assigned = transition_defect(self.defect, "ASSIGNED", actor="Orchestrator", owner="Frontend Engineer")
        progress = transition_defect(assigned, "IN_PROGRESS", actor="Frontend Engineer")
        submitted = transition_defect(progress, "FIX_SUBMITTED", actor="Frontend Engineer")
        qa = transition_defect(submitted, "QA_RETEST", actor="QA Testing Engineer")
        with self.assertRaises(ValueError):
            transition_defect(qa, "CLOSED", actor="QA Testing Engineer", retest_result="FAIL")
        closed = transition_defect(qa, "CLOSED", actor="QA Testing Engineer", retest_result="PASS", evidence="retest-123")
        self.assertEqual(closed["status"], "CLOSED")

    def test_failed_retest_reopens_defect(self):
        assigned = transition_defect(self.defect, "ASSIGNED", actor="Orchestrator", owner="Frontend Engineer")
        progress = transition_defect(assigned, "IN_PROGRESS", actor="Frontend Engineer")
        submitted = transition_defect(progress, "FIX_SUBMITTED", actor="Frontend Engineer")
        qa = transition_defect(submitted, "QA_RETEST", actor="QA Testing Engineer")
        reopened = transition_defect(qa, "REOPENED", actor="QA Testing Engineer", retest_result="FAIL")
        self.assertEqual(reopened["status"], "REOPENED")

if __name__ == "__main__":
    unittest.main()
