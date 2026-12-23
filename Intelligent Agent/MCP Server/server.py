"""MCP gateway. All orchestration remains in the Intelligent Agent service."""
from __future__ import annotations

import os
from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("intelligent-agent-gateway")
BASE_URL = os.getenv("INTELLIGENT_AGENT_URL", "").rstrip("/")
TIMEOUT = float(os.getenv("INTELLIGENT_AGENT_TIMEOUT", "15"))


def _request(method: str, path: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    if not BASE_URL:
        return {"status": "NOT_CONFIGURED", "error": "INTELLIGENT_AGENT_URL is not set."}
    try:
        response = httpx.request(method, f"{BASE_URL}{path}", json=payload, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
        return data if isinstance(data, dict) else {"status": "INVALID_RESPONSE", "data": data}
    except httpx.HTTPStatusError as exc:
        return {"status": "FAIL", "error": f"Intelligent Agent returned HTTP {exc.response.status_code}."}
    except (httpx.HTTPError, ValueError) as exc:
        return {"status": "FAIL", "error": str(exc)}


@mcp.tool()
def intelligent_agent_status() -> dict[str, Any]:
    """Check the configured Intelligent Agent service health endpoint."""
    return _request("GET", "/health")


@mcp.tool()
def intelligent_agent_handshake() -> dict[str, Any]:
    """Verify a real gateway-to-Intelligent-Agent handshake."""
    result = _request("POST", "/mcp/handshake", {"client": "intelligent-agent-gateway", "protocol": "HTTP"})
    if result.get("status") not in {"PASS", "OK", "READY"}:
        return {"status": "FAIL", "stage": "handshake", "response": result}
    return {"status": "PASS", "stage": "handshake", "response": result}


@mcp.tool()
def forward_to_intelligent_agent(action: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Forward a request to the Intelligent Agent; this gateway does not orchestrate work."""
    if not action or action.startswith("/") or ".." in action:
        return {"status": "FAIL", "error": "Invalid action name."}
    return _request("POST", f"/mcp/requests/{action}", payload)


if __name__ == "__main__":
    mcp.run()
