import ast
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
MCP_SERVER = REPOSITORY_ROOT / "Intelligent System" / "MCP Server" / "server.py"


class MCPContractTests(unittest.TestCase):
    def test_server_source_compiles_and_exposes_readiness_tools(self):
        source = MCP_SERVER.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(MCP_SERVER))
        functions = {
            node.name
            for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        expected = {
            "verify_agent_connection",
            "run_readiness_audit",
            "record_engineer_readiness",
            "record_runtime_check",
            "get_readiness_report",
        }
        self.assertTrue(expected.issubset(functions))


if __name__ == "__main__":
    unittest.main()
