"""Construct the MCP server and register its connection capabilities."""
from mcp.server.fastmcp import FastMCP

from Capabilities.bootstrap import bootstrap_instructions
from Capabilities.connection import connection_status
from Capabilities.discovery import discover_server
from Capabilities.handshake import perform_handshake


def create_server() -> FastMCP:
    server = FastMCP("intelligent-agent")
    server.tool(name="intelligent_agent_discover")(discover_server)
    server.tool(name="intelligent_agent_bootstrap")(bootstrap_instructions)
    server.tool(name="intelligent_agent_status")(connection_status)
    server.tool(name="intelligent_agent_handshake")(perform_handshake)
    return server
