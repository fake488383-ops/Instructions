"""MCP entry point for Intelligent System.

The connected AI agent remains the execution host. This server provides
Engineer Team discovery, scoped dispatch packets, and task-result tracking.
It does not execute project code or spawn independent LLM agents.
"""
from __future__ import annotations

import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

ROOT = Path(__file__).resolve().parent
TEAM_ROOT = ROOT / "Engineer Team"
TEAM_CONFIG_PATH = TEAM_ROOT / "TEAM_CONFIG.json"
SYSTEM_CONFIG_PATH = ROOT / "intelligent_system.config.json"

with TEAM_CONFIG_PATH.open("r", encoding="utf-8") as handle:
    TEAM_CONFIG: dict[str, Any] = json.load(handle)
with SYSTEM_CONFIG_PATH.open("r", encoding="utf-8") as handle:
    SYSTEM_CONFIG: dict[str, Any] = json.load(handle)

ENGINEERS = TEAM_CONFIG["engineers"]
ROUTING_KEYWORDS: dict[str, list[str]] = SYSTEM_CONFIG["routing_keywords"]
VALID_STATUSES = set(TEAM_CONFIG["statuses"])
TASKS: dict[str, dict[str, Any]] = {}

mcp = FastMCP(
    SYSTEM_CONFIG["mcp"]["server_name"],
    instructions=(
        "You are the Intelligent System gateway. Route work through the "
        "configured Engineer Team. Read engineer instructions and dispatch "
        "scoped assignments. The connected AI agent executes the work; "
        "never claim that an engineer ran independently."
    ),
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _find_engineer(role_id: str) -> dict[str, Any] | None:
    return next((item for item in ENGINEERS if item["role_id"] == role_id), None)


def _engineer_folder(engineer: dict[str, Any]) -> Path:
    folder = TEAM_ROOT / f'{engineer["sequence"]:02d} - {engineer["name"]}'
    resolved = folder.resolve()
    if TEAM_ROOT.resolve() not in resolved.parents:
        raise ValueError("Engineer folder path is outside Engineer Team.")
    return resolved


def _read_engineer_instructions(engineer: dict[str, Any]) -> str:
    path = _engineer_folder(engineer) / "ENGINEER.md"
    if not path.is_file():
        raise FileNotFoundError(f"Missing engineer instructions: {path.name}")
    return path.read_text(encoding="utf-8")


def _select_engineers(task: str, requested: list[str] | None) -> list[dict[str, Any]]:
    if requested:
        selected: list[dict[str, Any]] = []
        for role_id in requested:
            engineer = _find_engineer(role_id)
            if engineer is None:
                raise ValueError(f"Unknown engineer role_id: {role_id}")
            if engineer not in selected:
                selected.append(engineer)
        return selected

    text = task.casefold()
    scores: list[tuple[int, int, dict[str, Any]]] = []
    for engineer in ENGINEERS:
        keywords = ROUTING_KEYWORDS.get(engineer["role_id"], [])
        score = sum(1 for word in keywords if word.casefold() in text)
        if score:
            scores.append((score, -engineer["sequence"], engineer))

    scores.sort(reverse=True, key=lambda item: (item[0], item[1]))
    if not scores:
        # Architecture owns initial system-level analysis when no domain is clear.
        fallback = _find_engineer("architecture")
        return [fallback] if fallback else []
    limit = int(SYSTEM_CONFIG["routing"]["max_automatic_engineers"])
    return [entry[2] for entry in scores[:limit]]


def _health_check() -> dict[str, Any]:
    missing_files = []
    for engineer in ENGINEERS:
        expected = _engineer_folder(engineer) / "ENGINEER.md"
        if not expected.is_file():
            missing_files.append(str(expected.relative_to(ROOT)))
    role_ids = [item["role_id"] for item in ENGINEERS]
    duplicate_role_ids = sorted({role for role in role_ids if role_ids.count(role) > 1})
    unknown_routing_roles = sorted(set(ROUTING_KEYWORDS) - set(role_ids))
    count_ok = len(ENGINEERS) == TEAM_CONFIG["engineer_count"] == SYSTEM_CONFIG["team"]["expected_engineer_count"]
    ok = count_ok and not missing_files and not duplicate_role_ids and not unknown_routing_roles
    return {
        "status": "READY" if ok else "CONFIG_ERROR",
        "team_size": len(ENGINEERS),
        "configured_team_size": TEAM_CONFIG["engineer_count"],
        "missing_engineer_files": missing_files,
        "duplicate_role_ids": duplicate_role_ids,
        "unknown_routing_role_ids": unknown_routing_roles,
    }


@mcp.tool()
def system_status() -> dict[str, Any]:
    """Run a lightweight configuration and engineer-file readiness check."""
    health = _health_check()
    return {
        "system": SYSTEM_CONFIG["system_name"],
        **health,
        "transport": "MCP stdio",
        "task_tracking": "in-memory for this server session",
        "independent_engineer_runtimes": False,
    }


@mcp.tool()
def run_self_check() -> dict[str, Any]:
    """Validate team count, role IDs, routing references, and engineer instruction files."""
    return _health_check()


@mcp.tool()
def list_engineers() -> list[dict[str, Any]]:
    """List all configured engineers, role IDs, domains, and boundaries."""
    return [
        {
            "sequence": item["sequence"],
            "name": item["name"],
            "role_id": item["role_id"],
            "domain": item["domain"],
            "boundary": item["boundary"],
        }
        for item in ENGINEERS
    ]


@mcp.tool()
def get_engineer_instructions(role_id: str) -> dict[str, str]:
    """Read the authoritative ENGINEER.md for one role_id."""
    engineer = _find_engineer(role_id)
    if engineer is None:
        raise ValueError(f"Unknown engineer role_id: {role_id}")
    return {
        "engineer": engineer["name"],
        "role_id": role_id,
        "instructions": _read_engineer_instructions(engineer),
    }


@mcp.tool()
def dispatch_task(
    task_description: str,
    acceptance_criteria: list[str] | None = None,
    requested_engineers: list[str] | None = None,
    allowed_paths: list[str] | None = None,
    out_of_scope: list[str] | None = None,
    dependencies: list[str] | None = None,
    required_evidence: list[str] | None = None,
) -> dict[str, Any]:
    """Create a scoped task packet and route it to relevant Engineer Team roles.

    Use requested_engineers only when the task owner/roles are already known.
    Otherwise Intelligent System selects relevant roles from task wording.
    This tool dispatches instructions to the connected AI agent; it does not
    launch separate AI workers or execute repository changes itself.
    """
    if not task_description.strip():
        raise ValueError("task_description must not be empty.")

    selected = _select_engineers(task_description, requested_engineers)
    if not selected:
        raise RuntimeError("No engineers are configured.")

    task_id = f"IS-{uuid.uuid4().hex[:12].upper()}"
    criteria = acceptance_criteria or ["Complete the requested outcome within the assigned domain."]
    evidence = required_evidence or ["Changed paths", "Checks actually run", "Observed results and limitations"]
    assignments = []

    for index, engineer in enumerate(selected):
        instructions = _read_engineer_instructions(engineer)
        assignments.append({
            "engineer": engineer["name"],
            "role_id": engineer["role_id"],
            "accountability": "PRIMARY" if index == 0 else "SUPPORTING",
            "scope": engineer["domain"],
            "out_of_scope": out_of_scope or [engineer["boundary"]],
            "allowed_paths": allowed_paths or ["Project paths relevant to this task, subject to project instructions and domain ownership."],
            "dependencies": dependencies or [],
            "acceptance_criteria": criteria,
            "required_evidence": evidence,
            "handoff_target": engineer["handoff"],
            "engineer_instructions": instructions,
        })

    packet = {
        "task_id": task_id,
        "status": "DISPATCHED",
        "created_at": _utc_now(),
        "task_description": task_description,
        "primary_engineer": selected[0]["name"],
        "selected_engineers": [item["name"] for item in selected],
        "assignments": assignments,
        "execution_owner": "Connected AI agent",
        "execution_note": "The connected AI agent must carry out the assignments, respect project permissions, and report actual evidence.",
    }
    TASKS[task_id] = {
        "task_id": task_id,
        "status": "DISPATCHED",
        "created_at": packet["created_at"],
        "task_description": task_description,
        "selected_engineers": packet["selected_engineers"],
        "reports": [],
    }
    return packet


@mcp.tool()
def report_task_result(
    task_id: str,
    status: str,
    summary: str,
    evidence: list[str] | None = None,
    changed_paths: list[str] | None = None,
    next_handoff: str | None = None,
) -> dict[str, Any]:
    """Record the connected agent's actual result for a dispatched task."""
    task = TASKS.get(task_id)
    if task is None:
        raise ValueError("Unknown task_id. Dispatch the task in this server session first.")
    normalized = status.strip().upper()
    if normalized not in VALID_STATUSES:
        raise ValueError(f"status must be one of: {', '.join(sorted(VALID_STATUSES))}")
    report = {
        "reported_at": _utc_now(),
        "status": normalized,
        "summary": summary,
        "evidence": evidence or [],
        "changed_paths": changed_paths or [],
        "next_handoff": next_handoff,
        "reported_by": "Connected AI agent",
    }
    task["reports"].append(report)
    task["status"] = normalized
    return {"task_id": task_id, "recorded": True, "latest_report": report}


@mcp.tool()
def get_task_status(task_id: str) -> dict[str, Any]:
    """Get the latest status and reports for a task in this server session."""
    task = TASKS.get(task_id)
    if task is None:
        raise ValueError("Unknown task_id in this server session.")
    return task


if __name__ == "__main__":
    mcp.run(transport="stdio")
