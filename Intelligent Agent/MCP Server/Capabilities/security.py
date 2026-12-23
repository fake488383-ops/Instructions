"""Describe and enforce the bridge's conservative security boundary."""
def security_policy() -> dict:
    return {
        "transport": "stdio",
        "configuration_write": False,
        "outbound_network_access": False,
        "credential_handling": "No credentials are requested or returned by bridge capabilities.",
        "scope": "Connection, discovery, status and handshake only.",
        "engineer_activation": False,
        "guidance": [
            "Use trusted local project paths and a trusted AI client.",
            "Keep credentials out of MCP arguments and logs.",
            "Do not add filesystem, shell or network tools to this connection bridge.",
        ],
    }
