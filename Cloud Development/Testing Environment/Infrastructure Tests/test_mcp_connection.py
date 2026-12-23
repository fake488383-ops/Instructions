from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[3]
SERVER = ROOT / "Intelligent Agent" / "MCP Server" / "server.py"


def test_agents_discovery_points_to_mcp_connection_guide() -> None:
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    guide = ROOT / "Intelligent Agent" / "MCP Server" / "CONNECT.md"
    assert "MCP Server/CONNECT.md" in agents
    assert guide.is_file()


def test_stdio_mcp_bridge_reaches_intelligent_agent_runtime() -> None:
    async def exercise() -> None:
        params = StdioServerParameters(
            command=sys.executable,
            args=[str(SERVER)],
            cwd=str(ROOT),
        )
        async with stdio_client(params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                listed = await session.list_tools()
                names = {tool.name for tool in listed.tools}
                assert {"intelligent_agent_status", "intelligent_agent_handshake"} <= names

                status_result = await session.call_tool("intelligent_agent_status", {})
                assert not status_result.isError
                status = json.loads(status_result.content[0].text)
                assert status["runtime"] == "Intelligent Agent"
                assert status["runtime_state"] == "READY"
                assert status["runtime_status"]["state"] == "READY"
                assert status["connection_verified"] is True
                assert status["engineers_activated"] == 0
                assert status["engineers_required"] == 25

                handshake_result = await session.call_tool(
                    "intelligent_agent_handshake",
                    {"client": "Windows-CI-MCP-Test", "protocol": "MCP"},
                )
                assert not handshake_result.isError
                handshake = json.loads(handshake_result.content[0].text)
                assert handshake["success"] is True
                assert handshake["runtime"] == "Intelligent Agent"
                assert handshake["client"] == "Windows-CI-MCP-Test"
                assert handshake["protocol"] == "MCP"
                assert handshake["engineer_activation"] == "NOT_STARTED"

    asyncio.run(exercise())
