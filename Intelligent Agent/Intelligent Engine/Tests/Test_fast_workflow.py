"""Tests for fast development and readiness recovery workflow contracts."""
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
           return_value={"status": "VERIFICATION_INCOMPLETE", "development_ready": False})
    def test_follow_agents_includes_engine_owned_repair_retest_contract(self, _readiness, _cleanup):
        result = workflow.prepare_workflow("Follow AGENTS.md")

        self.assertEqual(result["mode"], "READINESS_ONLY")
        self.assertFalse(result["development_ready"])
        self.assertNotIn("execution_contract", result)
        recovery = result["recovery_contract"]
        self.assertEqual(recovery["recovery_owner"], "Intelligent Engine")
        self.assertEqual(recovery["execution_owner"], "Connected IDE AI Agent through existing MCP host capabilities")
        self.assertTrue(any("repair" in rule.lower() and "retest" in rule.lower()
                            for rule in recovery["policy"]))
        self.assertIn("Do not repeat an unchanged failed command.", recovery["policy"])
        self.assertIn("Development Ready", recovery["policy"][-2])

    @patch("workflow.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("workflow.evaluate_readiness_from_file",
           return_value={"status": "READY_FOR_DEVELOPMENT", "development_ready": True})
    def test_follow_agents_keeps_readiness_only_when_ready(self, _readiness, _cleanup):
        result = workflow.prepare_workflow("Follow AGENTS.md")

        self.assertEqual(result["mode"], "READINESS_ONLY")
        self.assertTrue(result["development_ready"])
        self.assertIn("recovery_contract", result)


    def test_follow_agents_returns_executable_sequence_for_connected_agent(self):
        with patch("workflow.run_due_cleanup", return_value={"status": "SKIPPED"}), patch(
            "workflow.evaluate_readiness_from_file",
            return_value={
                "status": "VERIFICATION_INCOMPLETE", "development_ready": False,
                "engineers": {"missing_or_failed": ["Architecture Engineer"]},
                "runtime_checks": {"missing_or_failed": ["qa_testing"]},
            },
        ):
            result = workflow.prepare_workflow("Follow AGENTS.md")
        directive = result["execution_directive"]
        self.assertTrue(directive["automatic_execution_required"])
        self.assertEqual(directive["protected_files"], ["AGENTS.md"])
        self.assertEqual(directive["roles_to_process_now"], ["Architecture Engineer"])
        self.assertEqual(directive["runtime_checks_to_process_now"], ["qa_testing"])
        self.assertEqual(len(directive["engineer_order"]), 25)
        self.assertIn("Do not ask the user to run a second prompt", directive["must_not"][0])
        self.assertIn("record_engineer_readiness", directive["sequence"][2]["action"])

    def test_empty_prompt_is_rejected(self):
        with self.assertRaises(ValueError):
            workflow.prepare_workflow("   ")


if __name__ == "__main__":
    unittest.main()
