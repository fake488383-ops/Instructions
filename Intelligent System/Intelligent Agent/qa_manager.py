"""Coordinates the two dedicated QA roles and enforces evidence-based gates."""
from __future__ import annotations

QA_ROLES = ("QA Automation Engineer", "QA Testing Engineer")


def qa_gate(automation_result: dict, manual_result: dict) -> dict:
    results = {
        "QA Automation Engineer": automation_result,
        "QA Testing Engineer": manual_result,
    }
    statuses = [str(item.get("status", "NOT_REPORTED")).upper() for item in results.values()]
    if all(status == "PASS" for status in statuses):
        overall = "PASS"
    elif any(status == "FAIL" for status in statuses):
        overall = "FAIL"
    else:
        overall = "BLOCKED"
    return {
        "status": overall,
        "results": results,
        "rule": "Both QA roles must provide actual evidence; missing results never count as PASS.",
    }
