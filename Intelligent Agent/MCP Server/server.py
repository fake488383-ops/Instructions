"""Local stdio MCP bridge to the in-process Intelligent Agent runtime.

This file is the executable entry point. Core registers MCP tools; Capabilities
provide connection-only functions. Work orchestration remains in Intelligent Agent.
"""
from __future__ import annotations

from Core.server_factory import create_server

mcp = create_server()


if __name__ == "__main__":
    mcp.run(transport="stdio")
