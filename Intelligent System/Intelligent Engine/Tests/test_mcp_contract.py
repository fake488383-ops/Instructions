import ast
import importlib.util
import json
import tempfile
import sys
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

    def test_mcp_server_module_imports_with_declared_dependency(self):
        spec = importlib.util.spec_from_file_location("intelligent_system_mcp_server", MCP_SERVER)
        self.assertIsNotNone(spec)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        self.assertEqual(module.SERVER_NAME, "Intelligent System")
        self.assertTrue(callable(module.verify_agent_connection))
        self.assertTrue(callable(module.run_readiness_audit))
        self.assertTrue(hasattr(module, "mcp"))
        self.assertEqual(module.system_status()["engine_status"], "GATEWAY_NOT_BOUND")

    def test_persisted_readiness_does_not_reuse_stale_agent_connection(self):
        spec = importlib.util.spec_from_file_location("intelligent_system_mcp_session_test", MCP_SERVER)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        original_path = module.SESSION_PATH
        try:
            with tempfile.TemporaryDirectory() as directory:
                state_path = Path(directory) / "readiness-session.json"
                state_path.write_text(json.dumps({
                    "agent_connection": {"status": "PASS", "client_name": "stale"},
                    "local_audit": {"status": "PASS"},
                    "engineer_checks": {"Architecture Engineer": {"status": "PASS"}},
                    "runtime_checks": {},
                }), encoding="utf-8")
                module.SESSION_PATH = state_path
                restored = module._load_readiness_session()
                self.assertIsNone(restored["agent_connection"])
                self.assertEqual(restored["local_audit"]["status"], "PASS")
                self.assertIn("Architecture Engineer", restored["engineer_checks"])
        finally:
            module.SESSION_PATH = original_path

    def test_mcp_local_audit_uses_case_correct_readiness_module(self):
        spec = importlib.util.spec_from_file_location("intelligent_system_mcp_audit_test", MCP_SERVER)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        result = module._run_local_audit(run_unit_tests=False)
        self.assertEqual(result["status"], "PASS", result["failed_checks"])
        self.assertFalse(result["development_ready"])


if __name__ == "__main__":
    unittest.main()
