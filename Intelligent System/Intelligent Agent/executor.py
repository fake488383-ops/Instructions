"""Execution adapter boundary between the Intelligent Agent and the host AI agent."""
from __future__ import annotations

from typing import Any, Protocol


class ExecutionAdapter(Protocol):
    def submit_task(self, task: dict[str, Any]) -> dict[str, Any]:
        """Submit a task to the connected host AI agent and return its acknowledgement."""
        ...


def dispatch(task: dict[str, Any], adapter: ExecutionAdapter) -> dict[str, Any]:
    if adapter is None:
        raise RuntimeError(
            "No host execution adapter is configured. Connect the MCP bridge to the "
            "Intelligent Agent before requesting autonomous execution."
        )
    return adapter.submit_task(task)
