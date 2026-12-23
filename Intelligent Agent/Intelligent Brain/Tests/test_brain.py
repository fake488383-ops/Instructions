import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Intelligent Brain"))
from brain import activate_all, validate_assessment_gate

class IntelligentBrainTests(unittest.TestCase):
    def test_activates_exactly_25_engineer_contexts(self):
        result = activate_all()
        self.assertEqual(result["status"], "ACTIVE")
        self.assertEqual(result["activated_engineers"], 25)
        self.assertEqual(len(result["engineers"]), 25)
        self.assertTrue(all(x["activation"] == "ACTIVE" for x in result["engineers"]))

    def test_blocks_until_all_25_assessments_are_complete(self):
        self.assertFalse(validate_assessment_gate([])["implementation_allowed"])

    def test_opens_gate_only_after_25_complete_assessments(self):
        names = [x["engineer"] for x in activate_all()["engineers"]]
        reports = [{"engineer": n, "findings": "Reviewed", "risks": "None found",
                    "requirements": "Met", "recommendations": "Proceed"} for n in names]
        result = validate_assessment_gate(reports)
        self.assertEqual(result["status"], "READY_TO_START")
        self.assertTrue(result["implementation_allowed"])

    def test_duplicate_assessments_do_not_replace_missing_engineers(self):
        names = [x["engineer"] for x in activate_all()["engineers"]]
        reports = [{"engineer": names[0], "findings": "x", "risks": "x",
                    "requirements": "x", "recommendations": "x"} for _ in range(25)]
        result = validate_assessment_gate(reports)
        self.assertFalse(result["implementation_allowed"])
        self.assertEqual(result["received"], 1)

if __name__ == "__main__":
    unittest.main()
