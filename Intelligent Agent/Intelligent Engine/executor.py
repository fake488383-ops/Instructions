"""Evidence boundary for the connected IDE AI Agent's direct MCP execution."""
from __future__ import annotations

from typing import Any


def accept_mcp_execution_result(task: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
    """Validate the envelope returned after the connected AI Agent invokes MCP tools directly."""
    if not isinstance(task, dict) or not task.get("task_id"):
        raise ValueError("A task_id is required.")
    if not isinstance(result, dict):
        raise TypeError("MCP execution result must be a structured object.")
    status = str(result.get("status", "")).upper()
    if status in {"APPROVAL_REQUIRED", "BLOCKED"}:
        return {"status": "BLOCKED", "task_id": task["task_id"], "evidence": result}
    if not status:
        raise ValueError("MCP execution result must include a status.")
    return {"status": status, "task_id": task["task_id"], "evidence": result,
            "execution_transport": "Direct MCP tool invocation by the connected IDE AI Agent",
            "agent_adapter_required": False}
