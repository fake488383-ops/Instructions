"""End-to-end MCP stdio handshake and tool discovery test."""
import asyncio
import sys
import unittest
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).resolve().parents[1] / "MCP Server" / "server.py"

class MCPServerIntegrationTests(unittest.TestCase):
    def test_stdio_handshake_discovers_and_invokes_health_tool(self):
        async def exercise():
            params = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
            async with stdio_client(params) as (read_stream, write_stream):
                async with ClientSession(read_stream, write_stream) as session:
                    await session.initialize()
                    listed = await session.list_tools()
                    names = {tool.name for tool in listed.tools}
                    self.assertIn("initialize_development", names)
                    self.assertIn("run_framework_self_audit", names)
                    self.assertIn("supervisor_readiness_check", names)
                    self.assertIn("bootstrap_agent_session", names)
                    self.assertIn("next_runtime_action", names)
                    self.assertIn("system_health", names)
                    self.assertIn("submit_task", names)
                    self.assertIn("record_qa_result", names)
                    self.assertIn("analyze_task_request", names)
                    self.assertIn("submit_specialist_plan", names)
                    self.assertIn("start_professional_workflow", names)
                    self.assertIn("record_acceptance_criterion", names)
                    expected_tools = {
                        "initialize_development", "run_framework_self_audit", "supervisor_readiness_check", "bootstrap_agent_session", "system_health",
                        "analyze_task_request", "submit_task", "submit_specialist_plan", "start_professional_workflow",
                        "record_acceptance_criterion", "get_task", "list_tasks",
                        "record_qa_result", "get_agent_feedback", "evaluate_task",
                        "list_available_tools", "check_tool", "plan_tool_install",
                        "install_tool", "run_tool", "auto_test_project",
                        "detect_project_technologies", "plan_project_tools",
                        "tool_health_report", "resource_snapshot", "learning_summary",
                        "recovery_guidance", "start_agent_runtime", "next_runtime_action", "report_runtime_action",
                        "get_runtime_status", "finalize_runtime_run", "cancel_runtime_run",
                        "register_agent_adapter", "get_agent_adapter",
                        "list_agent_adapters", "governance_startup_check", "governance_task_check",
                    }
                    self.assertTrue(expected_tools.issubset(names), f"Missing MCP tools: {expected_tools - names}")
                    result = await session.call_tool("system_health", {})
                    self.assertFalse(result.isError)
                    self.assertTrue(result.content)
        asyncio.run(exercise())

if __name__ == "__main__":
    unittest.main()
