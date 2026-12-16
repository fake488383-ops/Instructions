"""Evidence-gated learning and controlled self-improvement for Intelligent Engine.

Lessons are durable only when tied to verified outcomes. Source/policy changes are
never silently promoted: the connected IDE AI Agent implements an approved proposal,
then regression evidence is required before the proposal is marked promoted.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from config import RUNTIME_ROOT

LEARNING_ROOT = RUNTIME_ROOT / "learning"
LESSONS_PATH = LEARNING_ROOT / "verified_lessons.json"
PROPOSALS_PATH = LEARNING_ROOT / "improvement_proposals.json"


def _read(path: Path) -> list[dict[str, Any]]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, list) else []
    except (OSError, ValueError, TypeError):
        return []


def _write(path: Path, value: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def record_verified_lesson(task_id: str, issue_signature: str, lesson: str,
                           evidence: list[str], verification: dict[str, Any]) -> dict[str, Any]:
    """Persist a lesson only after an independently verified successful outcome."""
    if not all(isinstance(x, str) and x.strip() for x in (task_id, issue_signature, lesson)):
        raise ValueError("task_id, issue_signature and lesson are required.")
    if not isinstance(evidence, list) or not evidence or not all(str(x).strip() for x in evidence):
        raise ValueError("Inspectable evidence is required.")
    if not isinstance(verification, dict) or verification.get("status") != "PASS":
        raise ValueError("Only verified PASS outcomes can become durable lessons.")
    checks = verification.get("checks")
    if not isinstance(checks, list) or not checks or not all(
        isinstance(item, dict) and str(item.get("name", "")).strip()
        and item.get("result") == "PASS" and str(item.get("evidence", "")).strip()
        for item in checks
    ):
        raise ValueError("Verification must contain evidence-backed passing checks.")
    lessons = _read(LESSONS_PATH)
    existing = next((item for item in lessons if item.get("issue_signature") == issue_signature), None)
    record = {
        "task_id": task_id, "issue_signature": issue_signature, "lesson": lesson,
        "evidence": evidence, "verification": verification,
        "verified_at": datetime.now(timezone.utc).isoformat(),
        "occurrences": int(existing.get("occurrences", 0)) + 1 if existing else 1,
    }
    if existing:
        lessons[lessons.index(existing)] = record
    else:
        lessons.append(record)
    _write(LESSONS_PATH, lessons)
    return {"status": "RECORDED", "lesson": record}


def propose_improvement(proposal_id: str, component: str, change_summary: str,
                        rationale: str, evidence: list[str], regression_plan: list[str],
                        rollback_ref: str) -> dict[str, Any]:
    """Create a reviewable proposal; never mutate source code or protected policy."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", proposal_id):
        raise ValueError("Invalid proposal_id.")
    if not all(isinstance(x, str) and x.strip() for x in
               (component, change_summary, rationale, rollback_ref)):
        raise ValueError("Component, change, rationale and rollback_ref are required.")
    if not evidence or not regression_plan:
        raise ValueError("Evidence and a regression plan are required.")
    if any(name in component.casefold() for name in ("agents.md", "permission", "security boundary")):
        raise PermissionError("Protected instructions, permissions and security boundaries cannot be self-modified.")
    proposals = _read(PROPOSALS_PATH)
    if any(item.get("proposal_id") == proposal_id for item in proposals):
        raise ValueError("proposal_id already exists.")
    item = {
        "proposal_id": proposal_id, "component": component, "change_summary": change_summary,
        "rationale": rationale, "evidence": evidence, "regression_plan": regression_plan,
        "rollback_ref": rollback_ref, "status": "PROPOSED",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    proposals.append(item)
    _write(PROPOSALS_PATH, proposals)
    return {"status": "PROPOSED", "proposal": item,
            "next_owner": "Connected IDE AI Agent under Intelligent Engine direction"}


def promote_improvement(proposal_id: str, regression_result: dict[str, Any]) -> dict[str, Any]:
    """Promote a proposal only after captured regression tests pass and rollback exists."""
    proposals = _read(PROPOSALS_PATH)
    item = next((entry for entry in proposals if entry.get("proposal_id") == proposal_id), None)
    if item is None:
        raise KeyError(f"Unknown improvement proposal: {proposal_id}")
    if not isinstance(regression_result, dict) or regression_result.get("status") != "PASS":
        raise ValueError("Regression result must be PASS.")
    checks = regression_result.get("checks")
    if not isinstance(checks, list) or not checks or not all(
        isinstance(check, dict) and str(check.get("command", "")).strip()
        and str(check.get("working_directory", "")).strip()
        and check.get("exit_code") == 0 and isinstance(check.get("passed"), int)
        and check.get("passed") > 0 and check.get("failed") == 0
        for check in checks
    ):
        raise ValueError("Promotion requires actual passing regression command evidence.")
    item["status"] = "PROMOTED"
    item["regression_result"] = regression_result
    item["promoted_at"] = datetime.now(timezone.utc).isoformat()
    _write(PROPOSALS_PATH, proposals)
    return {"status": "PROMOTED", "proposal": item}
