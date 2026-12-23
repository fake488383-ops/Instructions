"""Discover MCP bridge paths and verify local entry points exist."""
from pathlib import Path
SERVER_ROOT = Path(__file__).resolve().parents[1]
AGENT_ROOT = SERVER_ROOT.parent

def discover_server() -> dict:
    entry_point = SERVER_ROOT / "server.py"
    requirements = SERVER_ROOT / "requirements.txt"
    connect_guide = SERVER_ROOT / "CONNECT.md"
    runtime_entry = AGENT_ROOT / "Runtime" / "agent_runtime.py"
    files = {
        "server_entry_point": entry_point.is_file(),
        "requirements_file": requirements.is_file(),
        "connection_guide": connect_guide.is_file(),
        "runtime_entry_point": runtime_entry.is_file(),
    }
    return {
        "server_name": "intelligent-agent", "transport": "stdio",
        "entry_point": str(entry_point), "working_directory": str(AGENT_ROOT.parent),
        "requirements_file": str(requirements), "connection_guide": str(connect_guide),
        "runtime_entry_point": str(runtime_entry), "files": files,
        "ready": all(files.values()),
        "capabilities": ["discovery", "bootstrap", "connection_status", "handshake",
            "error_handling", "reconnection_guidance", "security_policy",
            "compatibility_info", "performance_snapshot", "health_snapshot"],
        "client_configuration_write_performed": False,
    }
