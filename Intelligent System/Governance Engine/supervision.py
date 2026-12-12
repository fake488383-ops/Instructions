"""Task lifecycle and handoff supervision."""
from typing import Any

def review_task(task: dict[str, Any]) -> dict[str, Any]:
    reports = task.get("reports", [])
    status = reports[-1].get("status") if reports else task.get("status", "NOT VERIFIED")
    handoff = reports[-1].get("next_handoff") if reports else None
    known = {"DISPATCHED", "PASS", "FAIL", "BLOCKED", "NOT VERIFIED", "PARTIAL"}
    issues = []
    if status not in known: issues.append("Unknown task lifecycle status")
    if status == "PASS" and not reports[-1].get("evidence"): issues.append("PASS is missing evidence references")
    if status in {"FAIL", "BLOCKED", "PARTIAL", "NOT VERIFIED"}: issues.append("Task is not fully complete")
    return {"task_id": task.get("task_id"), "status": status,
            "decision": "ACCEPTED_FOR_REVIEW" if status == "PASS" and not issues else "FOLLOW_UP_REQUIRED",
            "next_handoff": handoff, "issues": issues, "report_count": len(reports)}
