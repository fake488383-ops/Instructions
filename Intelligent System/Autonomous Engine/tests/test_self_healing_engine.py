import sys
import unittest
from pathlib import Path

ENGINE_DIRECTORY = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE_DIRECTORY))

from self_healing_engine import (
    has_failed_strategy,
    status_after_attempt,
    status_after_verification,
    validate_attempt_budget,
)


class SelfHealingPolicyTests(unittest.TestCase):
    def test_unbounded_and_explicit_attempt_budget(self):
        self.assertIsNone(validate_attempt_budget(None))
        self.assertEqual(validate_attempt_budget(8), 8)
        with self.assertRaises(ValueError):
            validate_attempt_budget(0)

    def test_identical_failed_strategy_is_detected(self):
        attempts = [{"result": "FAILED", "strategy": "Repair Qt deployment"}]
        self.assertTrue(has_failed_strategy(attempts, "repair qt deployment"))
        self.assertFalse(has_failed_strategy(attempts, "Use clean build"))

    def test_failed_attempt_continues_until_pass_or_blocker(self):
        self.assertEqual(status_after_attempt("FAILED", 1, None), "retry_ready")
        self.assertEqual(status_after_attempt("FAILED", 80, None), "retry_ready")
        self.assertEqual(status_after_attempt("FAILED", 8, 8), "blocked_retry_budget_exhausted")

    def test_repair_requires_independent_verification(self):
        self.assertEqual(status_after_attempt("FIXED", 1, 8), "awaiting_verification")
        self.assertEqual(status_after_verification("PASS", 1, 8), "resolved")
        self.assertEqual(status_after_verification("FAIL", 1, 8), "retry_ready")
        self.assertEqual(status_after_verification("FAIL", 80, None), "retry_ready")


if __name__ == "__main__":
    unittest.main()
