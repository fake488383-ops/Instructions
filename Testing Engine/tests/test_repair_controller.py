"""Tests for bounded repair, QA closure and verified learning."""
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Diagnose.repair_controller import RepairCase, classify_failure, repair_is_authorized


class RepairControllerTests(unittest.TestCase):
    def make_case(self, max_attempts=2):
        return RepairCase("case-1", "PRODUCT_DEFECT", "Backend Engineer",
                          max_attempts=max_attempts)

    def test_repair_loop_requires_qa_and_regression(self):
        case = self.make_case()
        case.transition("DIAGNOSING")
        case.root_cause = "Null handling"
        case.evidence.append("repro.txt")
        case.transition("ASSIGNED")
        case.transition("REPAIRING")
        case.begin_attempt()
        case.fix_evidence.append("patch.diff")
        case.transition("QA_RETEST")
        with self.assertRaises(ValueError):
            case.close()
        case.qa_passed = True
        case.regression_passed = True
        case.close()
        self.assertEqual(case.status, "CLOSED")

    def test_attempt_budget_is_bounded(self):
        case = self.make_case(max_attempts=1)
        case.transition("DIAGNOSING")
        case.transition("ASSIGNED")
        case.transition("REPAIRING")
        case.begin_attempt()
        case.request_retry()
        self.assertEqual(case.status, "BLOCKED")

    def test_lesson_requires_verified_closure(self):
        case = self.make_case()
        with self.assertRaises(ValueError):
            case.record_verified_lesson(root_cause="x", fix="y", verification="z")
        case.transition("DIAGNOSING")
        case.transition("ASSIGNED")
        case.transition("REPAIRING")
        case.begin_attempt()
        case.fix_evidence.append("patch")
        case.transition("QA_RETEST")
        case.qa_passed = case.regression_passed = True
        case.close()
        case.record_verified_lesson(root_cause="x", fix="y", verification="tests pass")
        self.assertTrue(case.lesson["verified"])

    def test_failure_classification_and_safety(self):
        self.assertEqual(classify_failure(permission=True), "PERMISSION_BLOCK")
        self.assertFalse(repair_is_authorized("destructive_data_change"))
        self.assertTrue(repair_is_authorized("local_reversible_code_edit"))

    def test_invalid_transition_rejected(self):
        with self.assertRaises(ValueError):
            self.make_case().transition("CLOSED")


if __name__ == "__main__":
    unittest.main()
