"""Expose the bridge security boundary and restricted registered-tool scope."""
def security_policy() -> dict:
    return {"transport": "stdio",
        "registered_scope": ["discovery", "bootstrap", "connection_status", "handshake",
            "error_diagnostics", "reconnection_guidance", "security_policy",
            "compatibility_info", "performance_snapshot", "health_snapshot"],
        "configuration_write": False, "outbound_network_access": False,
        "credential_handling": "No credentials are requested, stored or returned by bridge capabilities.",
        "filesystem_mutation": False, "shell_execution": False, "engineer_activation": False,
        "scope": "Connection, discovery, status and handshake only.",
        "enforcement": {"only_registered_tools_exposed": True,
            "no_project_work_tools_registered": True, "no_engineer_activation_tools_registered": True},
        "guidance": ["Keep credentials out of MCP arguments and logs.",
            "Do not add filesystem, shell or network tools to this connection bridge.",
            "Keep task orchestration and Engineer activation inside Intelligent Agent."]}
