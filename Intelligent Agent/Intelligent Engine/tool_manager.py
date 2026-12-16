"""Intelligent Engine-side policy and usage metadata for managed tools.

Tool Manager is a passive shared folder/reference. This module does not install,
update, or uninstall software; an Engineer or Intelligent Engine performs
authorized host operations and records evidence here.
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

TOOL_MANAGER_ROOT = "Intelligent Agent/Tool Manager"
ENGINE_ROOT = Path(__file__).resolve().parent
TOOL_USAGE_PATH = ENGINE_ROOT / "runtime" / "tool_usage.json"
UNUSED_TOOL_RETENTION_DAYS = 30


def _read_usage(path: Path = TOOL_USAGE_PATH) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def record_tool_usage(
    tool_name: str,
    owner: str,
    install_path: str,
    version: str,
    *,
    install_scope: str,
    task_id: str,
    verification_evidence: str,
    consumers: list[str] | None = None,
    dependencies: list[str] | None = None,
    now: datetime | None = None,
    metadata_path: Path = TOOL_USAGE_PATH,
) -> dict[str, Any]:
    """Persist verified tool-use metadata after a real host invocation."""
    if not all(isinstance(value, str) and value.strip() for value in (
        tool_name, owner, install_path, version, install_scope, task_id, verification_evidence
    )):
        raise ValueError("Tool identity, owner, install path/scope, verified version, task ID, and evidence are required.")
    timestamp = (now or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat()
    data = _read_usage(metadata_path)
    data[tool_name] = {
        "tool_name": tool_name,
        "owner": owner,
        "install_path": install_path,
        "install_scope": install_scope,
        "version": version,
        "task_id": task_id,
        "verification_evidence": verification_evidence,
        "consumers": sorted(set(consumers or [])),
        "dependencies": sorted(set(dependencies or [])),
        "last_used_at": timestamp,
        "verification": "RECORDED_AFTER_REAL_HOST_INVOCATION",
    }
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = metadata_path.with_suffix(metadata_path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(metadata_path)
    return data[tool_name]


def unused_tool_candidates(
    *,
    now: datetime | None = None,
    metadata_path: Path = TOOL_USAGE_PATH,
) -> list[dict[str, Any]]:
    """Return 30-day-unused candidates; never uninstall or delete anything."""
    current = now or datetime.now(timezone.utc)
    candidates = []
    for name, item in _read_usage(metadata_path).items():
        try:
            last_used = datetime.fromisoformat(item["last_used_at"])
            if last_used.tzinfo is None:
                last_used = last_used.replace(tzinfo=timezone.utc)
            days_unused = (current - last_used).total_seconds() / 86400
        except (KeyError, TypeError, ValueError):
            continue
        if days_unused >= UNUSED_TOOL_RETENTION_DAYS:
            candidates.append({**item, "days_unused": round(days_unused, 2), "candidate_for_review": True})
    return candidates


def assess_tool_need(
    project_type: str,
    required_checks: list[str],
    *,
    engineer: str | None = None,
    tool_name: str | None = None,
) -> dict[str, Any]:
    """Assess a task-specific tool request without claiming host execution."""
    return {
        "project_type": project_type,
        "requesting_engineer": engineer,
        "tool_name": tool_name,
        "required_checks": required_checks,
        "owner": "Intelligent Engine / requesting Engineer",
        "tool_manager_role": "passive shared folder and reference only",
        "managed_root": TOOL_MANAGER_ROOT,
        "policy": [
            "Check existing host and shared installations before installing",
            "Reuse compatible tools and avoid duplicate installations",
            "An Engineer may install a missing tool genuinely required for its domain task within permissions",
            "Intelligent Engine may perform or coordinate discovery, installation, verification, usage review, updates, and removal",
            "Tool Manager is a passive folder; it never performs actions or runs as a service",
            "Validate domain relevance, compatibility, dependencies, security, licensing, permissions, and sharing scope",
            "Require Owner approval for paid subscriptions, license purchases, credentials, and high-risk or system-wide changes unless already explicitly authorized",
            "Record actual install scope/path, version, consumers, dependencies, last-used time, and verification evidence after real use",
            "A 30-day-unused tool is only a removal candidate; check all consumers, active tasks, project references, dependencies, and task requirements first",
            "Do not claim a tool is installed or verified without live host evidence",
            "Never bypass host permissions or security controls",
        ],
        "status": "ASSESSMENT_REQUIRED",
    }


def may_remove_tool(
    *,
    days_unused: float,
    active_consumers: int,
    active_tasks: int,
    dependencies_present: bool,
    project_references_present: bool,
    rollback_required: bool,
    task_requirements_present: bool,
) -> bool:
    """Approve removal consideration only after every consumer/dependency check passes."""
    return (
        days_unused >= UNUSED_TOOL_RETENTION_DAYS
        and active_consumers == 0
        and active_tasks == 0
        and not dependencies_present
        and not project_references_present
        and not rollback_required
        and not task_requirements_present
    )


def build_tool_removal_plan(
    tool_name: str, *, now: datetime | None = None,
    metadata_path: Path = TOOL_USAGE_PATH, active_consumers: int | None = None,
    active_tasks: int | None = None, dependencies_present: bool | None = None,
    project_references_present: bool | None = None, rollback_required: bool | None = None,
    task_requirements_present: bool | None = None,
) -> dict[str, Any]:
    """Engine decision packet for 30-day-unused tools; actual uninstall is host-executed."""
    item = _read_usage(metadata_path).get(tool_name)
    if not item:
        return {"status": "NOT_FOUND", "tool_name": tool_name}
    candidates = {entry["tool_name"]: entry for entry in unused_tool_candidates(now=now, metadata_path=metadata_path)}
    candidate = candidates.get(tool_name)
    if not candidate:
        return {"status": "RETAIN", "tool_name": tool_name,
                "reason": "Tool has not reached 30 days without recorded use."}
    checks_known = all(value is not None for value in (active_consumers, active_tasks, dependencies_present, project_references_present, rollback_required, task_requirements_present))
    if not checks_known:
        return {"status": "RETAIN", "tool": candidate,
                "reason": "Removal safety checks are incomplete; unknown consumers or dependencies must never be treated as zero."}
    safe = may_remove_tool(
        days_unused=candidate["days_unused"], active_consumers=active_consumers,
        active_tasks=active_tasks, dependencies_present=dependencies_present,
        project_references_present=project_references_present,
        rollback_required=rollback_required, task_requirements_present=task_requirements_present,
    )
    return {
        "status": "READY_FOR_HOST_REMOVAL" if safe else "RETAIN",
        "tool": candidate,
        "decision_owner": "Intelligent Engine",
        "execution_owner": "Connected AI Agent through authorized MCP host operations",
        "checks": {"active_consumers": active_consumers, "active_tasks": active_tasks,
                   "dependencies_present": dependencies_present,
                   "project_references_present": project_references_present,
                   "rollback_required": rollback_required,
                   "task_requirements_present": task_requirements_present},
        "rule": "Never remove a shared tool until every consumer, active task, dependency, project reference, rollback need and current task requirement is clear.",
    }


def record_tool_removal(
    tool_name: str, *, host_removal_evidence: str, approved_plan: dict[str, Any],
    metadata_path: Path = TOOL_USAGE_PATH,
) -> dict[str, Any]:
    """Forget metadata only after the connected host agent confirms real removal."""
    if not isinstance(approved_plan, dict) or approved_plan.get("status") != "READY_FOR_HOST_REMOVAL" or approved_plan.get("tool", {}).get("tool_name") != tool_name:
        raise PermissionError("A current Engine-approved removal plan for this exact tool is required.")
    if not host_removal_evidence.strip():
        raise ValueError("Evidence of actual host-side removal is required.")
    data = _read_usage(metadata_path)
    if tool_name not in data:
        return {"status": "NOT_FOUND", "tool_name": tool_name}
    removed = data.pop(tool_name)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = metadata_path.with_suffix(metadata_path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    temporary.replace(metadata_path)
    return {"status": "REMOVAL_RECORDED", "tool_name": tool_name,
            "previous_record": removed, "host_removal_evidence": host_removal_evidence.strip()}
