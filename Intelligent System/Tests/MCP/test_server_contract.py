import ast
import unittest
from pathlib import Path

SERVER = Path(__file__).resolve().parents[2] / "server.py"

class MCPServerContractTests(unittest.TestCase):
    def test_required_tools_are_declared(self):
        tree = ast.parse(SERVER.read_text(encoding="utf-8"))
        names = {node.name for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
        required = {"system_status", "dispatch_task", "report_task_result", "intelligence_modules_status",
                    "record_agent_activity", "get_agent_activity", "governance_review_task",
                    "run_architecture_review", "create_dependency_plan"}
        self.assertTrue(required.issubset(names), sorted(required - names))
    def test_governance_and_core_wiring_are_present(self):
        source = SERVER.read_text(encoding="utf-8")
        self.assertIn("Governance Engine", source)
        self.assertIn("from Core import", source)
        self.assertIn("EXPLICIT_HOST_REPORTED_EVENTS_ONLY", (Path(__file__).resolve().parents[2] / "Core" / "agent_monitor.py").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
