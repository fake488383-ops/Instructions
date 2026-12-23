"""Return safe setup guidance; this capability does not edit client files."""
from .discovery import discover_server


def bootstrap_instructions() -> dict:
    info = discover_server()
    return {
        "ready": True,
        "server": info["server_name"],
        "transport": info["transport"],
        "entry_point": info["entry_point"],
        "working_directory": info["working_directory"],
        "requirements_file": info["requirements_file"],
        "steps": [
            "Identify the active AI client and consult its official MCP configuration instructions.",
            "Inspect the existing client configuration and preserve unrelated entries.",
            "Register this server as a stdio process using the absolute Python executable and entry-point paths.",
            "Install the dependency from the supplied requirements file only if it is missing.",
            "Use the client's supported reload or restart action.",
            "Discover the MCP tools and call intelligent_agent_handshake to verify the runtime response.",
        ],
        "automatic_client_config_edit": False,
        "warning": "The MCP server cannot modify an AI client's configuration unless that client explicitly provides an authorized file-edit capability.",
    }
