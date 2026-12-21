"""MCP gateway for Intelligent Agent.

This server only exposes MCP tools and forwards requests to Intelligent Brain.
It does not perform task analysis, engineer orchestration, or project execution.
"""

from __future__ import annotations

import os
from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("intelligent-agent")

BRAIN_URL = os.environ.get(
    "INTELLIGENT_BRAIN_URL", "http://127.0.0.1:8765"
).rstrip("/")
DEFAULT_PROJECT_ROOT = os.environ.get("INTELLIGENT_PROJECT_ROOT", "").strip()
REQUEST_TIMEOUT = float(os.environ.get("INTELLIGENT_BRAIN_TIMEOUT", "30"))


async def _brain_request(
    method: str,
    path: str,
    payload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Forward one request to the Brain API without adding orchestration logic."""
    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            response = await client.request(
                method,
                f"{BRAIN_URL}{path}",
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            if isinstance(data, dict):
                return data
            return {"status": "success", "data": data}
    except httpx.HTTPStatusError as exc:
        return {
            "status": "error",
            "code": "BRAIN_HTTP_ERROR",
            "http_status": exc.response.status_code,
            "message": exc.response.text[:2000],
        }
    except (httpx.HTTPError, ValueError) as exc:
        return {
            "status": "error",
            "code": "BRAIN_UNAVAILABLE",
            "message": str(exc),
            "brain_url": BRAIN_URL,
        }


@mcp.tool()
async def intelligent_brain_status() -> dict[str, Any]:
    """Check whether the Intelligent Brain service is reachable."""
    return await _brain_request("GET", "/health")


@mcp.tool()
async def submit_task(
    task: str,
    project_root: str = "",
) -> dict[str, Any]:
    """Submit a project task to Intelligent Brain for analysis and orchestration."""
    cleaned_task = task.strip()
    if not cleaned_task:
        return {
            "status": "error",
            "code": "EMPTY_TASK",
            "message": "Task description must not be empty.",
        }

    root = project_root.strip() or DEFAULT_PROJECT_ROOT
    payload: dict[str, Any] = {"task": cleaned_task}
    if root:
        payload["project_root"] = root

    return await _brain_request("POST", "/tasks", payload)


@mcp.tool()
async def get_task_status(task_id: str) -> dict[str, Any]:
    """Retrieve the current state and result of a task managed by Intelligent Brain."""
    cleaned_id = task_id.strip()
    if not cleaned_id:
        return {
            "status": "error",
            "code": "EMPTY_TASK_ID",
            "message": "Task ID must not be empty.",
        }
    return await _brain_request("GET", f"/tasks/{cleaned_id}")


if __name__ == "__main__":
    # MCP stdio transport is compatible with MCP-capable desktop/IDE clients.
    mcp.run(transport="stdio")
