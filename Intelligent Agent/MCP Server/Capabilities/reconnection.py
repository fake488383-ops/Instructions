"""Return an actionable bounded recovery policy for the AI client."""
def reconnection_guidance() -> dict:
    return {"reconnect_owner": "AI_CLIENT", "automatic_server_reconnect": False,
        "client_recovery_policy": {"restart_server_process": True, "max_attempts": 5,
            "backoff_seconds": [1, 2, 4, 8, 16],
            "after_restart": ["Reinitialize the MCP session.", "Rediscover available tools.",
                "Call intelligent_agent_handshake.", "Mark connected only when handshake succeeds."]},
        "steps": ["Detect process exit, transport closure or request timeout in the AI client.",
            "Record a sanitized diagnostic in the AI client's logs.",
            "Restart the configured stdio process with bounded exponential backoff.",
            "Reinitialize MCP and rediscover tools.", "Verify runtime with intelligent_agent_handshake.",
            "Stop retrying after the configured attempt limit and report failure."],
        "note": "This capability supplies the recovery policy; actual restart is performed by the AI client."}
