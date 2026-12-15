"""Build and render a truthful CLI Task Final Report from recorded evidence.

This module returns report content only. It never creates or writes a report file.
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
from typing import Any


def _cell(value: Any) -> str:
    if value is None:
        rendered = "NOT REPORTED"
    elif isinstance(value, str):
        rendered = value
    else:
        rendered = json.dumps(value, ensure_ascii=False, indent=2)
    return rendered.replace("|", "\\|").replace("\n", "<br>")


def render_final_report_markdown(report: dict[str, Any]) -> str:
    """Render completion first, followed by the four canonical report sections."""
    execution = report.get("execution", {})
    qa = report.get("qa", {})
    results = qa.get("results", {}) if isinstance(qa, dict) else {}
    qa_details = {
        "Execution and verification": execution,
        "QA Automation Engineer": results.get("QA Automation Engineer", qa.get("automation", "NOT REPORTED")),
        "QA Testing Engineer": results.get("QA Testing Engineer", qa.get("manual", "NOT REPORTED")),
        "Blockers": report.get("blockers", "NONE"),
        "Remaining work": report.get("remaining_work", "NONE"),
        "Next action and owner": report.get("next_action", "NONE"),
    }
    rows = [
        ("Completion Status", {
            "task_id": report.get("task_id"),
            "description": report.get("prompt"),
            "overall_status": report.get("status"),
            "generated_at": report.get("generated_at"),
        }),
        ("Before / After Comparison", report.get("before_after", "Not supplied")),
        ("Engineering Work Summary", report.get("engineering_summary", report.get("evidence", []))),
        ("QA Testing & Verification", qa_details),
        ("Improvement Suggestions", report.get("suggestions", "Not supplied")),
    ]
    lines = [
        "# Task Final Report",
        "",
        "| Section | Details |",
        "|---|---|",
    ]
    lines.extend(f"| {name} | {_cell(value)} |" for name, value in rows)
    return "\n".join(lines) + "\n"

def build_final_report(task: dict[str, Any], execution: dict[str, Any],
                       qa: dict[str, Any], evidence: list[dict[str, Any]]) -> dict[str, Any]:
    execution_status = str(execution.get("status", "NOT_REPORTED")).upper()
    qa_status = str(qa.get("status", "NOT_REPORTED")).upper()
    qa_reason = qa.get("reason")
    qa_valid = qa_status == "PASS" or (
        qa_status == "NOT_APPLICABLE" and isinstance(qa_reason, str) and bool(qa_reason.strip())
    )
    complete = execution_status == "PASS" and qa_valid
    suggestions = task.get("suggestions", [])
    suggestions_valid = isinstance(suggestions, list) and len(suggestions) == 7
    suggestions_payload = {
        "required_count": 7,
        "provided_count": len(suggestions) if isinstance(suggestions, list) else 0,
        "valid": suggestions_valid,
        "items": suggestions if isinstance(suggestions, list) else [],
    }
    report = {
        "task_id": task.get("task_id"),
        "prompt": task.get("prompt"),
        "status": "COMPLETED" if complete else "NOT_COMPLETED",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "before_after": task.get("before_after", "Not supplied"),
        "engineering_summary": task.get("engineering_summary", evidence),
        "execution": execution,
        "qa": qa,
        "evidence": evidence,
        "blockers": task.get("blockers", "NONE"),
        "remaining_work": task.get("remaining_work", "NONE"),
        "next_action": task.get("next_action", "NONE"),
        "suggestions": suggestions_payload,
        "completion_rule": "Execution must be evidence-backed PASS; each QA stage must be PASS or justified NOT_APPLICABLE.",
    }
    report["markdown"] = render_final_report_markdown(report)
    return report
