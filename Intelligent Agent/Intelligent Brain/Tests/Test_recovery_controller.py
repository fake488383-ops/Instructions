"""Tests for the Intelligent Brain recovery controller."""
from __future__ import annotations
import json
import sys
import tempfile
import unittest
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME))
from RecoveryController import (
    inspect_mcp_configuration, run_recovery_preflight, verify_session_capabilities,
    REQUIRED_MCP_TOOLS,
)


class RecoveryControllerTests(unittest.TestCase):
    def test_missing_config_is_explicit_not_ready(self):
        with tempfile.TemporaryDirectory() as temp:
            result = inspect_mcp_configuration(temp, home=Path(temp) / "empty-home")
        self.assertEqual(result["status"], "CONFIGURATION_NOT_FOUND")
        self.assertFalse(result.get("live_connection_verified", False))

    def test_valid_local_config_does_not_claim_live_connection(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            script = root / "Server.py"
            script.write_text("# fixture\n", encoding="utf-8")
            config = root / "opencode.json"
            config.write_text(json.dumps({"mcp": {"intelligent-agent": {
                "type": "local", "command": sys.executable,
                "args": [str(script)], "enabled": True
            }}}), encoding="utf-8")
            result = inspect_mcp_configuration(root, home=root / "empty-home")
        self.assertEqual(result["status"], "CLIENT_HANDSHAKE_REQUIRED")
        self.assertFalse(result["live_connection_verified"])
        self.assertTrue(result["configurations"][0]["resolved_server_script"].endswith("Server.py"))

    def test_case_only_server_filename_mismatch_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "Server.py").write_text("# fixture\n", encoding="utf-8")
            (root / "opencode.json").write_text(json.dumps({"mcpServers": {
                "intelligent-agent": {"command": sys.executable, "args": ["server.py"]}
            }}), encoding="utf-8")
            result = inspect_mcp_configuration(root, home=root / "empty-home")
        self.assertEqual(result["status"], "LOCAL_CONFIG_REPAIR_REQUIRED")
        self.assertTrue(result["configurations"][0]["case_mismatch"])

    def test_missing_session_tool_blocks_capability_gate(self):
        result = verify_session_capabilities(["start_task"])
        self.assertEqual(result["status"], "MCP_TOOLS_INCOMPLETE")
        self.assertIn("record_runtime_check", result["missing_tools"])

    def test_complete_session_tools_pass(self):
        result = verify_session_capabilities(list(REQUIRED_MCP_TOOLS))
        self.assertEqual(result["status"], "MCP_SESSION_CAPABILITIES_VERIFIED")
        self.assertTrue(result["live_connection_verified"])

    def test_preflight_persists_checkpoint(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            state = root / "Intelligent Agent" / "recovery.json"
            result = run_recovery_preflight(root, state, home=root / "home")
            self.assertTrue(state.is_file())
            self.assertEqual(result["checkpoint"], "LOCAL_PREFLIGHT_COMPLETE")
            self.assertEqual(json.loads(state.read_text(encoding="utf-8"))["status"],
                             "CONFIGURATION_NOT_FOUND")


if __name__ == "__main__":
    unittest.main()
