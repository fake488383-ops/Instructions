"""Evidence-based workflow gate decisions."""
from __future__ import annotations


def decide_next_action(execution_status: str, automation_status: str | None = None,
                       manual_status: str | None = None) -> str:
    execution = execution_status.upper()
    if execution in {"FAIL", "ERROR"}:
        return "FIX_AND_RETEST"
    if execution != "PASS":
        return "CONTINUE_EXECUTION"
    if automation_status is None or manual_status is None:
        return "REQUEST_MISSING_QA"
    qa = (automation_status.upper(), manual_status.upper())
    if "FAIL" in qa:
        return "FIX_AND_RETEST"
    if all(status == "PASS" for status in qa):
        return "GENERATE_COMPLETION_REPORT"
    return "RESOLVE_BLOCKERS"
