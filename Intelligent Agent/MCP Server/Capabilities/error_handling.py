"""Classify MCP bridge errors and return safe diagnostic guidance."""
def diagnose_error(error: str = "") -> dict:
    message = (error or "").strip()
    lowered = message.lower()
    if any(term in lowered for term in ("timeout", "timed out")):
        category, action = "TIMEOUT", "Check runtime responsiveness and client timeout settings."
    elif any(term in lowered for term in ("connection", "broken pipe", "closed")):
        category, action = "CONNECTION", "Check that the MCP process is running and inspect client logs."
    elif any(term in lowered for term in ("import", "module", "modulenotfound")):
        category, action = "DEPENDENCY", "Verify the configured Python executable and install server requirements if missing."
    elif any(term in lowered for term in ("permission", "denied", "access")):
        category, action = "PERMISSION", "Check filesystem permissions and the client's MCP process permissions."
    else:
        category, action = "UNKNOWN", "Inspect the MCP client and server stderr logs; do not expose secrets."
    return {"category": category, "recommended_action": action, "input_received": bool(message)}
