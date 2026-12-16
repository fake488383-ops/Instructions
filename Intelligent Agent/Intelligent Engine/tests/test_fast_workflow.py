"""Tests for the fast, selective Intelligent Engine workflow contract."""
import unittest
from unittest.mock import patch

import workflow


class FastWorkflowTests(unittest.TestCase):
    @patch("workflow.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("workflow.create_plan", return_value={"task": {"task_id": "test-1"}})
    def test_development_returns_fast_parallel_contract(self, _plan, _cleanup):
        result = workflow.prepare_workflow("Build a small feature")

        self.assertEqual(result["mode"], "DEVELOPMENT")
        self.assertEqual(result["status"], "EXECUTION_CONTRACT_READY")
        contract = result["execution_contract"]
        self.assertEqual(contract["profile"], "FAST_SELECTIVE_PARALLEL")
        self.assertIn("minimum relevant Domain Engineers", contract["engineer_selection"])
        self.assertTrue(any("parallel" in rule.lower() for rule in contract["execution_rules"]))
        self.assertTrue(any("QA Automation Engineer" in rule and "QA Testing Engineer" in rule
                            for rule in contract["execution_rules"]))
        self.assertIn("not proof", contract["execution_claim"])

    @patch("workflow.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("workflow.evaluate_readiness_from_file",
           return_value={"status": "BLOCKED", "development_ready": False})
    def test_follow_agents_stays_readiness_only(self, _readiness, _cleanup):
        result = workflow.prepare_workflow("Follow AGENTS.md")

        self.assertEqual(result["mode"], "READINESS_ONLY")
        self.assertFalse(result["development_ready"])
        self.assertNotIn("execution_contract", result)

    def test_empty_prompt_is_rejected(self):
        with self.assertRaises(ValueError):
            workflow.prepare_workflow("   ")


if __name__ == "__main__":
    unittest.main()
