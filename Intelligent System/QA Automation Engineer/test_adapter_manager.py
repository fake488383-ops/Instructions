"""Unit tests for the dynamic agent adapter registry."""
import tempfile
import unittest
import sys
from pathlib import Path
ADAPTER_ROOT = Path(__file__).resolve().parents[1] / "Adapters"
if str(ADAPTER_ROOT) not in sys.path:
    sys.path.insert(0, str(ADAPTER_ROOT))
import adapter_manager

class AdapterManagerTests(unittest.TestCase):
    def setUp(self):
        self.old = adapter_manager.ADAPTER_ROOT
        self.temp = tempfile.TemporaryDirectory()
        adapter_manager.ADAPTER_ROOT = Path(self.temp.name) / "Adapters"
    def tearDown(self):
        adapter_manager.ADAPTER_ROOT = self.old
        self.temp.cleanup()
    def test_register_and_retrieve_agent(self):
        result = adapter_manager.register_agent("Example Agent", "Example Agent",
            ["mcp_tools", "project_read"], True, ["MCP initialize + tools/list succeeded"])
        self.assertEqual(result["status"], "CONNECTED")
        profile = adapter_manager.get_agent("example-agent")
        self.assertTrue(profile["mcp_connected"])
        self.assertIn("project_read", profile["capabilities"])
        self.assertEqual(profile["verified_capabilities"], [])
        self.assertEqual(adapter_manager.register_agent("agent-two", "Agent Two", ["subagents"], True,
            ["MCP connected"], {"subagents": "Native subagent dispatch test succeeded"})["verified_capabilities"], ["subagents"])
    def test_unverified_connection_is_not_ready(self):
        result = adapter_manager.register_agent("test-agent", "Test Agent", [], False)
        self.assertEqual(result["status"], "CONNECTION_NOT_VERIFIED")
    def test_reject_unknown_capability(self):
        with self.assertRaises(ValueError):
            adapter_manager.register_agent("test", "Test", ["permission_bypass"], False)
    def test_reject_path_traversal(self):
        with self.assertRaises(ValueError):
            adapter_manager.register_agent("../../outside", "Bad", [], False)

if __name__ == "__main__":
    unittest.main()
