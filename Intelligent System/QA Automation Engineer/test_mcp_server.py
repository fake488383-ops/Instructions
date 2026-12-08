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
                    self.assertIn("system_health", names)
                    self.assertIn("submit_task", names)
                    self.assertIn("record_qa_result", names)
                    self.assertIn("analyze_task_request", names)
                    self.assertIn("submit_specialist_plan", names)
                    self.assertIn("record_acceptance_criterion", names)
                    self.assertIn("auto_test_project", names)
                    result = await session.call_tool("system_health", {})
                    self.assertFalse(result.isError)
                    self.assertTrue(result.content)
        asyncio.run(exercise())

if __name__ == "__main__":
    unittest.main()
