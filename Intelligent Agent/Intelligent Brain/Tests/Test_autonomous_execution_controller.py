import json
import sys
import tempfile
import unittest
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME))

from AutonomousExecutionController import AutonomousExecutionController


class AutonomousExecutionControllerTests(unittest.TestCase):
    def test_contract_assigns_decision_and_execution_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            controller = AutonomousExecutionController(directory, Path(directory) / "state.json")
            contract = controller.build_contract(["verify_agent_connection"])
            self.assertEqual(contract["decision_owner"], "Intelligent Brain")
            self.assertEqual(contract["host_execution_actor"], "Connected IDE AI Agent through authorized MCP tools")
            self.assertEqual(contract["status"], "MCP_TOOLS_INCOMPLETE")
            self.assertIn("AGENTS.md", contract["protected_paths"])

    def test_missing_tool_inventory_is_not_treated_as_connected(self):
        with tempfile.TemporaryDirectory() as directory:
            controller = AutonomousExecutionController(directory, Path(directory) / "state.json")
            contract = controller.build_contract()
            self.assertEqual(contract["status"], "MCP_CAPABILITY_EVIDENCE_REQUIRED")
            self.assertTrue(contract["missing_mcp_tools"])

    def test_repeated_failed_strategy_requires_change(self):
        with tempfile.TemporaryDirectory() as directory:
            state_path = Path(directory) / "state.json"
            controller = AutonomousExecutionController(directory, state_path)
            first = controller.record_action_result("action-1", "same-plan", "FAIL", "exit 1")
            second = controller.record_action_result("action-1", "same-plan", "FAIL", "exit 1 again")
            self.assertEqual(first["status"], "RECOVERY_REQUIRED")
            self.assertEqual(second["status"], "STRATEGY_CHANGE_REQUIRED")
            self.assertFalse(second["new_attempt_recorded"])

    def test_changed_strategy_is_recorded_and_pass_completes(self):
        with tempfile.TemporaryDirectory() as directory:
            state_path = Path(directory) / "state.json"
            controller = AutonomousExecutionController(directory, state_path)
            controller.record_action_result("action-2", "strategy-a", "FAIL", "failed")
            result = controller.record_action_result("action-2", "strategy-b", "PASS", "verified")
            self.assertEqual(result["status"], "ACTION_COMPLETED")
            stored = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(stored["actions"]["action-2"]["status"], "COMPLETED")
            self.assertEqual(len(stored["actions"]["action-2"]["attempts"]), 2)

    def test_invalid_status_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            controller = AutonomousExecutionController(directory, Path(directory) / "state.json")
            with self.assertRaises(ValueError):
                controller.record_action_result("action-3", "strategy", "UNKNOWN", "evidence")


if __name__ == "__main__":
    unittest.main()
