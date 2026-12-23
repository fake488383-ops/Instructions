"""Provide client-neutral information for discovering this MCP server."""
from pathlib import Path

SERVER_ROOT = Path(__file__).resolve().parents[1]
AGENT_ROOT = SERVER_ROOT.parent


def discover_server() -> dict:
    return {
        "server_name": "intelligent-agent",
        "transport": "stdio",
        "entry_point": str(SERVER_ROOT / "server.py"),
        "working_directory": str(SERVER_ROOT.parent.parent),
        "requirements_file": str(SERVER_ROOT / "requirements.txt"),
        "connection_guide": str(SERVER_ROOT / "CONNECT.md"),
        "runtime_entry_point": str(AGENT_ROOT / "Runtime" / "agent_runtime.py"),
        "capabilities": [
            "discovery", "bootstrap", "connection_status", "handshake",
            "error_handling", "reconnection_guidance", "security_policy",
            "compatibility_info", "performance_snapshot", "health_snapshot"
        ],
        "client_configuration": "Use the active AI client's documented MCP stdio configuration; formats and reload methods differ by client.",
        "configuration_write_performed": False,
    }
