"""Validate local MCP prerequisites and provide a client setup plan."""
from importlib.util import find_spec
from pathlib import Path
from .discovery import discover_server

def bootstrap_instructions() -> dict:
    info = discover_server()
    server_file = Path(info["entry_point"])
    requirements_file = Path(info["requirements_file"])
    runtime_file = Path(info["runtime_entry_point"])
    checks = {
        "server_entry_point": server_file.is_file(),
        "requirements_file": requirements_file.is_file(),
        "runtime_entry_point": runtime_file.is_file(),
        "mcp_dependency_importable": find_spec("mcp") is not None,
    }
    ready = all(checks.values())
    return {
        "ready": ready, "status": "READY" if ready else "ACTION_REQUIRED",
        "server": info["server_name"], "transport": info["transport"],
        "entry_point": str(server_file), "working_directory": info["working_directory"],
        "requirements_file": str(requirements_file), "checks": checks,
        "steps": [
            "Identify the active AI client and consult its official MCP configuration instructions.",
            "Preserve existing client configuration and register this server once as a stdio process.",
            "Use absolute Python executable, server entry-point path and repository working directory.",
            "Install MCP dependency only if missing in the selected Python environment.",
            "Reload or restart the MCP process using the AI client's supported controls.",
            "Discover tools and call intelligent_agent_handshake; report connected only after success.",
        ],
        "client_configuration_modified": False, "server_process_started": False, "owner": "AI_CLIENT",
    }
