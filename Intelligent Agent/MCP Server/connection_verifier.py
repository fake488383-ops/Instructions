"""Evidence-based verification; no PASS without a successful live handshake."""
from __future__ import annotations
import os
import httpx


def verify() -> dict:
    base = os.getenv("INTELLIGENT_AGENT_URL", "").rstrip("/")
    if not base:
        return {"status": "NOT_READY", "blocker": "INTELLIGENT_AGENT_URL is not configured."}
    try:
        health = httpx.get(base + "/health", timeout=10)
        health.raise_for_status()
        handshake = httpx.post(
            base + "/mcp/handshake",
            json={"client": "intelligent-agent-gateway", "protocol": "HTTP"},
            timeout=10,
        )
        handshake.raise_for_status()
        body = handshake.json()
        if not isinstance(body, dict) or body.get("status") not in {"PASS", "OK", "READY"}:
            return {"status": "FAIL", "stage": "handshake", "response": body}
        return {"status": "PASS", "health_http": health.status_code, "handshake": body}
    except (httpx.HTTPError, ValueError) as exc:
        return {"status": "FAIL", "error": str(exc)}
