"""Classify common bridge errors and return safe actionable diagnostics."""
def diagnose_error(error: str = "", error_code: str = "") -> dict:
    message = (error or "").strip()
    lowered = message.lower()
    if any(term in lowered for term in ("timeout", "timed out")):
        category, action, retryable = "TIMEOUT", "Check runtime responsiveness; retry with a bounded timeout.", True
    elif any(term in lowered for term in ("connection", "broken pipe", "closed", "eof")):
        category, action, retryable = "CONNECTION", "Ask the AI client to restart the stdio process and reinitialize MCP.", True
    elif any(term in lowered for term in ("import", "module", "modulenotfound")):
        category, action, retryable = "DEPENDENCY", "Verify configured Python interpreter and MCP package installation.", False
    elif any(term in lowered for term in ("permission", "denied", "access")):
        category, action, retryable = "PERMISSION", "Verify process and project-folder permissions.", False
    elif any(term in lowered for term in ("protocol", "initialize", "handshake")):
        category, action, retryable = "PROTOCOL", "Verify MCP client/server compatibility and repeat initialization.", True
    else:
        category, action, retryable = "UNKNOWN", "Inspect sanitized MCP client and server stderr logs.", False
    return {"category": category, "error_code": error_code or None,
        "recommended_action": action, "retryable": retryable,
        "diagnostic_received": bool(message or error_code), "raw_error_returned": False}
