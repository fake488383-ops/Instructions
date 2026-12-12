import unittest
from Core.safety_policy_engine import evaluate_action
from Core.recovery_manager import validate_rollback_request
from Core.self_improvement_engine import propose_improvement

class SecurityBoundaryTests(unittest.TestCase):
    def test_destructive_action_requires_approval(self):
        result = evaluate_action("delete production database")
        self.assertFalse(result["allowed_to_proceed"])
        self.assertTrue(result["approval_required"])
    def test_explicit_approval_is_recorded_not_execution(self):
        result = validate_rollback_request("CP-1", "ROLLBACK CP-1", False)
        self.assertEqual(result["status"], "ROLLBACK_PLAN_READY")
        self.assertFalse(result["rollback_executed"])
    def test_self_improvement_never_changes_safety_policy(self):
        result = propose_improvement("slow planning", ["benchmark.json"], "reduce latency", "medium")
        self.assertFalse(result["safety_policy_changes_allowed"])
        self.assertFalse(result["changes_applied"])

if __name__ == "__main__":
    unittest.main()
