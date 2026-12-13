"""Unit tests for Quantum Computing Engineer assessment engine."""
import unittest
from quantum_computing_engineer.engine import ROLE, REQUIRED_EVIDENCE, assess_task, verify_evidence


class EngineerEngineTests(unittest.TestCase):
    def test_domain_signal_is_detected(self):
        result = assess_task("Please review qubit changes")
        self.assertEqual(result.engineer, ROLE)
        self.assertTrue(result.relevant)
        self.assertEqual(result.status, "REVIEW_REQUIRED")
        self.assertTrue(result.recommended_actions)

    def test_unrelated_task_is_not_claimed(self):
        result = assess_task("Write a poem about a sunny afternoon")
        self.assertFalse(result.relevant)
        self.assertEqual(result.status, "NO_DOMAIN_MATCH")

    def test_empty_task_is_rejected(self):
        with self.assertRaises(ValueError):
            assess_task("   ")

    def test_evidence_requires_every_item(self):
        result = verify_evidence({})
        self.assertEqual(result["status"], "INCOMPLETE")
        self.assertEqual(set(result["missing"]), set(REQUIRED_EVIDENCE))

    def test_complete_evidence_passes(self):
        result = verify_evidence({name: True for name in REQUIRED_EVIDENCE})
        self.assertEqual(result["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
