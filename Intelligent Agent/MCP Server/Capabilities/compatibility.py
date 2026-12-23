"""Publish client-neutral MCP compatibility information."""
def compatibility_info() -> dict:
    return {
        "transport": "stdio",
        "protocol": "MCP",
        "client_configuration": "Client-specific; follow the active client's official MCP configuration format.",
        "python_entry_point": "server.py",
        "supported_client_types": ["MCP-compatible AI coding clients"],
        "client_config_modified_by_server": False,
    }
