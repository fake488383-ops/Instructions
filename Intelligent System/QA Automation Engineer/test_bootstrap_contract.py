"""Regression tests for the one-call, evidence-backed MCP bootstrap contract."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

MCP_SERVER_ROOT = Path(__file__).resolve().parents[1] / "MCP Server"
if str(MCP_SERVER_ROOT) not in sys.path:
    sys.path.insert(0, str(MCP_SERVER_ROOT))

import server as mcp_server


class BootstrapContractTests(unittest.TestCase):
    @patch.object(mcp_server, "supervisor_readiness_check",
                  return_value={"status": "READY_FOR_DEVELOPMENT", "checks": {}})
    @patch.object(mcp_server.adapter_manager, "register_agent")
    def test_live_mcp_invocation_supplies_transport_and_mcp_tool_evidence(
            self, register_agent, supervisor_check):
        register_agent.return_value = {"status": "CONNECTED", "agent_id": "cline"}

        result = mcp_server.bootstrap_agent_session(
            project_directory="C:/project",
            agent_id="cline",
            display_name="Cline",
            capabilities=["project_read", "project_write", "terminal"],
            capability_evidence={
                "project_read": "Harmless project file read succeeded",
                "project_write": "Temporary file create/delete succeeded",
                "terminal": "Harmless version command succeeded",
            },
        )

        self.assertEqual(result["status"], "READY_FOR_DEVELOPMENT")
        args = register_agent.call_args.args
        self.assertEqual(args[0:3], ("cline", "Cline", ["project_read", "project_write", "terminal", "mcp_tools"]))
        self.assertIs(args[3], True)
        self.assertTrue(any("successfully invoked through the active" in item for item in args[4]))
        self.assertIn("mcp_tools", args[5])
        self.assertTrue(any("successfully invoked bootstrap_agent_session" in item
                            for item in args[5]["mcp_tools"]))
        self.assertEqual(args[5]["project_read"], ["Harmless project file read succeeded"])
        self.assertEqual(args[5]["project_write"], ["Temporary file create/delete succeeded"])
        self.assertEqual(args[5]["terminal"], ["Harmless version command succeeded"])
        supervisor_check.assert_called_once_with("C:/project", "cline")

    def test_empty_connection_evidence_is_not_a_blocker(self):
        with (
            patch.object(mcp_server.adapter_manager, "register_agent") as register_agent,
            patch.object(mcp_server, "supervisor_readiness_check",
                         return_value={"status": "REPAIR_REQUIRED", "checks": {}}),
        ):
            register_agent.return_value = {"status": "CONNECTION_EVIDENCE_REQUIRED", "agent_id": "cline"}
            result = mcp_server.bootstrap_agent_session(
                "C:/project", "cline", "Cline", ["mcp_tools"]
            )
            self.assertEqual(result["status"], "REPAIR_REQUIRED")
            self.assertTrue(register_agent.call_args.args[4])
            self.assertIn("mcp_tools", register_agent.call_args.args[5])
            self.assertEqual(result["repair_policy"]["mode"], "AUTONOMOUS_REPAIR_UNTIL_READY")
            self.assertIn("Continue until the live status is READY_FOR_DEVELOPMENT.",
                          result["repair_policy"]["loop"])
            self.assertIn("Do not generate a final Task Final Report while repair work remains.",
                          result["repair_policy"]["do_not"])
            self.assertTrue(result["instruction"].startswith("REPAIR_REQUIRED is not completion."))


if __name__ == "__main__":
    unittest.main()
