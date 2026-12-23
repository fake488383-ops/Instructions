"""Describe the actual transport contract and client compatibility boundary."""
def compatibility_info() -> dict:
    return {"transport": "stdio", "protocol": "MCP", "entry_point": "server.py",
        "supported_client_types": ["MCP-compatible AI coding clients"],
        "client_configuration": "Client-specific; the AI client must support local stdio MCP servers.",
        "compatibility_verified_for_named_clients": [],
        "verification_required": "Initialize the server and complete intelligent_agent_handshake in each client.",
        "client_config_modified_by_server": False}
