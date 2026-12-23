"""Local stdio MCP bridge to the in-process Intelligent Agent runtime.

The bridge exposes connection tools only. All operational orchestration remains
outside this MCP Server.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

AGENT_ROOT = Path(__file__).resolve().parents[1]
if str(AGENT_ROOT) not in sys.path:
    sys.path.insert(0, str(AGENT_ROOT))

from Runtime.agent_runtime import handshake, status  # noqa: E402

mcp = FastMCP("intelligent-agent")


@mcp.tool()
def intelligent_agent_status() -> dict[str, Any]:
    """Read the actual in-process Intelligent Agent runtime status."""
    return status()


@mcp.tool()
def intelligent_agent_handshake(client: str = "mcp-client", protocol: str = "MCP") -> dict[str, Any]:
    """Verify a live MCP-tool-to-Intelligent-Agent-runtime request/response."""
    return handshake(client=client, protocol=protocol)


if __name__ == "__main__":
    mcp.run(transport="stdio")
