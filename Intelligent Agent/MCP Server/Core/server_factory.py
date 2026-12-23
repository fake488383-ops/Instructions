"""Construct the MCP server and register connection-only capabilities."""
from mcp.server.fastmcp import FastMCP

from Capabilities.bootstrap import bootstrap_instructions
from Capabilities.compatibility import compatibility_info
from Capabilities.connection import connection_status
from Capabilities.discovery import discover_server
from Capabilities.error_handling import diagnose_error
from Capabilities.handshake import perform_handshake
from Capabilities.health_monitoring import health_snapshot
from Capabilities.performance import performance_snapshot
from Capabilities.reconnection import reconnection_guidance
from Capabilities.security import security_policy


def create_server() -> FastMCP:
    server = FastMCP("intelligent-agent")
    server.tool(name="intelligent_agent_discover")(discover_server)
    server.tool(name="intelligent_agent_bootstrap")(bootstrap_instructions)
    server.tool(name="intelligent_agent_status")(connection_status)
    server.tool(name="intelligent_agent_handshake")(perform_handshake)
    server.tool(name="intelligent_agent_diagnose_error")(diagnose_error)
    server.tool(name="intelligent_agent_reconnection_guidance")(reconnection_guidance)
    server.tool(name="intelligent_agent_security_policy")(security_policy)
    server.tool(name="intelligent_agent_compatibility")(compatibility_info)
    server.tool(name="intelligent_agent_performance")(performance_snapshot)
    server.tool(name="intelligent_agent_health")(health_snapshot)
    return server
