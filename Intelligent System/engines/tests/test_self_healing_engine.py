import sys
import unittest
from pathlib import Path

INTELLIGENT_SYSTEM_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(INTELLIGENT_SYSTEM_ROOT))

from engines.self_healing_engine import (
    has_failed_strategy,
    status_after_attempt,
    status_after_verification,
    validate_attempt_budget,
)


class SelfHealingPolicyTests(unittest.TestCase):
    def test_default_and_hard_attempt_budget(self):
        self.assertEqual(validate_attempt_budget(8), 8)
        with self.assertRaises(ValueError):
            validate_attempt_budget(13)

    def test_identical_failed_strategy_is_detected(self):
        attempts = [{"result": "FAILED", "strategy": "Repair Qt deployment"}]
        self.assertTrue(has_failed_strategy(attempts, "repair qt deployment"))
        self.assertFalse(has_failed_strategy(attempts, "Use clean build"))

    def test_failed_attempt_retries_until_budget_exhausted(self):
        self.assertEqual(status_after_attempt("FAILED", 1, 8), "retry_ready")
        self.assertEqual(status_after_attempt("FAILED", 8, 8), "blocked_retry_budget_exhausted")

    def test_repair_requires_independent_verification(self):
        self.assertEqual(status_after_attempt("FIXED", 1, 8), "awaiting_verification")
        self.assertEqual(status_after_verification("PASS", 1, 8), "resolved")
        self.assertEqual(status_after_verification("FAIL", 1, 8), "retry_ready")


if __name__ == "__main__":
    unittest.main()
