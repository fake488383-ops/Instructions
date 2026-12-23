"""Provide client-owned recovery guidance; the server never reconnects outward."""
def reconnection_guidance() -> dict:
    return {
        "reconnect_owner": "AI_CLIENT",
        "automatic_server_reconnect": False,
        "steps": [
            "Check whether the MCP stdio process exited.",
            "Read the AI client's MCP error log.",
            "Restart the configured MCP server through the AI client's supported controls.",
            "Rediscover tools and call intelligent_agent_handshake.",
        ],
        "note": "For stdio transport, the AI client owns process lifecycle and reconnection."
    }
