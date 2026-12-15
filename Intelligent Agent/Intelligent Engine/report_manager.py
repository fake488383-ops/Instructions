"""Builds a truthful final task report from recorded evidence."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def build_final_report(task: dict[str, Any], execution: dict[str, Any],
                       qa: dict[str, Any], evidence: list[dict[str, Any]]) -> dict[str, Any]:
    statuses = [str(execution.get("status", "NOT_REPORTED")).upper(),
                str(qa.get("status", "NOT_REPORTED")).upper()]
    complete = all(status == "PASS" for status in statuses)
    return {
        "task_id": task.get("task_id"),
        "prompt": task.get("prompt"),
        "status": "COMPLETED" if complete else "NOT_COMPLETED",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "execution": execution,
        "qa": qa,
        "evidence": evidence,
        "completion_rule": "Only evidence-backed PASS results qualify as completed.",
    }
