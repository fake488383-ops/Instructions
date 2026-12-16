"""Consolidated Intelligent Engine runtime."""
from __future__ import annotations
import argparse, json, os, re, tempfile, unittest
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

# --- Config.py ---
"""Central configuration for Intelligent Engine."""
from pathlib import Path
import os

AGENT_ROOT = Path(__file__).resolve().parent.parent
SYSTEM_ROOT = AGENT_ROOT.parent
REPOSITORY_ROOT = SYSTEM_ROOT.parent
ENGINEER_TEAM_ROOT = SYSTEM_ROOT / "Engineer Team"
MCP_SERVER_ROOT = SYSTEM_ROOT / "MCP Server"
REPORTS_ROOT = AGENT_ROOT / "runtime" / "reports"
TASKS_ROOT = AGENT_ROOT / "runtime" / "tasks"

# The host AI agent remains responsible for workspace execution.
AI_AGENT_NAME = os.getenv("INTELLIGENT_AI_AGENT", "Kilo Code")
# Operational data retention: one fixed 30-day limit.
RETENTION_DAYS = 30
CLEANUP_INTERVAL_HOURS = 24
RUNTIME_ROOT = AGENT_ROOT / "runtime"
TEMP_ROOT = RUNTIME_ROOT / "temp"
LOGS_ROOT = RUNTIME_ROOT / "logs"
ARTIFACTS_ROOT = RUNTIME_ROOT / "artifacts"
# REPORTS_ROOT and TASKS_ROOT above are also subject to the 30-day policy.

# --- Core/Task_manager.py ---
"""Small persistent task identity/state primitives."""

from datetime import datetime, timezone
from uuid import uuid4
from typing import Any


def create_task(prompt: str) -> dict[str, Any]:
    clean = prompt.strip()
    if not clean:
        raise ValueError("Prompt must not be empty.")
    return {
        "task_id": f"IS-{uuid4().hex[:12].upper()}",
        "prompt": clean,
        "status": "RECEIVED",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }

# --- Architecture_manager.py ---
"""Project architecture and file-placement policy helpers."""

from pathlib import Path


def inspect_project(root: str | Path) -> dict[str, object]:
    project_root = Path(root).expanduser().resolve()
    if not project_root.is_dir():
        raise NotADirectoryError(project_root)
    return {
        "project_root": str(project_root),
        "top_level_entries": sorted(item.name for item in project_root.iterdir()),
        "policy": (
            "Inspect existing conventions first. Reuse established architecture, naming, "
            "and locations; do not create duplicate or root-level clutter."
        ),
    }


def validate_destination(project_root: str | Path, destination: str | Path) -> Path:
    root = Path(project_root).expanduser().resolve()
    target = (root / destination).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Destination escapes the authorized project root.")
    return target

# --- Executor.py ---
"""Evidence boundary for the connected IDE AI Agent's direct MCP execution."""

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

# --- Coordination_manager.py ---
"""Engine-owned task evidence evaluation and reporting decisions.

The connected AI Agent performs host execution and activates Engineer profiles.
This module validates submitted evidence and decides the next workflow stage.
It never performs product-code edits or host commands.
"""

from typing import Any

DOMAIN_ENGINEERS = (
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
)
QA_ROLES = ("QA Automation Engineer", "QA Testing Engineer")
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE"}


def validate_engineer_report(report: dict[str, Any], *, task_id: str,
                             selected_engineers: list[str]) -> list[str]:
    errors: list[str] = []
    if not isinstance(report, dict):
        return ["Engineer report must be an object."]
    if report.get("task_id") != task_id:
        errors.append("Report task_id does not match the active task.")
    engineer = report.get("engineer")
    if engineer not in selected_engineers or engineer not in DOMAIN_ENGINEERS:
        errors.append("Report is not from a Domain Engineer selected for this task.")
    status = str(report.get("status", "")).upper()
    if status not in VALID_STATUSES:
        errors.append("Report status is invalid.")
    if status == "NO_CHANGE":
        if not str(report.get("rationale", "")).strip():
            errors.append("NO_CHANGE requires a written rationale.")
    else:
        if not str(report.get("completed_work", "")).strip() and status == "PASS":
            errors.append("PASS requires a completed_work summary.")
        evidence = report.get("evidence")
        if not isinstance(evidence, list) or not evidence or not all(str(x).strip() for x in evidence):
            errors.append("Report requires non-empty evidence.")
    if status == "PASS":
        test = report.get("self_test")
        if not isinstance(test, dict) or str(test.get("outcome", "")).upper() != "PASS":
            errors.append("PASS requires a passing Engineer self-test.")
        elif not isinstance(test.get("checks"), list) or not test["checks"]:
            errors.append("Self-test requires executed checks.")
        elif not isinstance(test.get("evidence"), list) or not test["evidence"]:
            errors.append("Self-test requires evidence.")
    return errors


def evaluate_engineering_gate(task: dict[str, Any]) -> dict[str, Any]:
    selected = task.get("selected_engineers", [])
    reports = task.get("engineer_reports", {})
    missing, unresolved, accepted = [], [], []
    for role in selected:
        report = reports.get(role) if isinstance(reports, dict) else None
        if not isinstance(report, dict):
            missing.append(role)
            continue
        errors = validate_engineer_report(report, task_id=task.get("task_id", ""),
                                          selected_engineers=selected)
        if errors:
            unresolved.append({"engineer": role, "errors": errors})
        elif str(report.get("status", "")).upper() in {"PASS", "NO_CHANGE"}:
            accepted.append(role)
        else:
            unresolved.append({"engineer": role, "status": report.get("status"),
                               "evidence": report.get("evidence", [])})
    passed = not missing and not unresolved
    return {
        "status": "PASS" if passed else "WAITING_FOR_ENGINEERS" if missing else "REPAIR_REQUIRED",
        "passed": passed, "selected": selected, "accepted": accepted,
        "missing_reports": missing, "unresolved_reports": unresolved,
        "reporting_owner": "Intelligent Engine",
    }


def _qa_evidence_is_executed(role: str, result: dict[str, Any]) -> tuple[bool, str]:
    """Require machine-checkable execution evidence; prose claims and check names are insufficient."""
    import json
    raw = result.get("evidence", "")
    try:
        evidence = json.loads(raw) if isinstance(raw, str) else raw
    except (TypeError, ValueError):
        return False, "Evidence must be a JSON object containing actual execution details."
    if not isinstance(evidence, dict):
        return False, "Evidence must be a JSON object."
    if result.get("status") == "NOT_APPLICABLE":
        valid = bool(result.get("reason")) and evidence.get("not_applicable") is True and bool(evidence.get("discovery_evidence"))
        return valid, "NOT_APPLICABLE requires concrete discovery evidence proving no applicable runnable target."
    if role == "QA Automation Engineer":
        commands = evidence.get("commands")
        valid_commands = isinstance(commands, list) and bool(commands) and all(
            isinstance(item, dict) and str(item.get("command", "")).strip()
            and str(item.get("working_directory", "")).strip()
            and item.get("exit_code") == 0
            and isinstance(item.get("passed"), int) and item.get("passed") > 0
            and item.get("failed") == 0
            for item in commands
        )
        return valid_commands, "Automation PASS requires executed commands, working directories, zero exit codes, passing test counts, and zero failures."
    launch = evidence.get("launch")
    interactions = evidence.get("interactions")
    valid_launch = (
        isinstance(launch, dict)
        and bool(str(launch.get("artifact_path", "")).strip())
        and launch.get("attempted") is True
        and launch.get("result") == "PASS"
        and isinstance(launch.get("pid"), int) and launch.get("pid") > 0
        and isinstance(interactions, list) and bool(interactions)
        and all(isinstance(item, dict) and str(item.get("action", "")).strip()
                and item.get("result") == "PASS" and str(item.get("evidence", "")).strip()
                for item in interactions)
    )
    return valid_launch, "QA Testing PASS requires the actual application artifact, a successful launch attempt, and passing real UI/workflow interactions."


def evaluate_qa_gate(task: dict[str, Any]) -> dict[str, Any]:
    qa = task.get("qa", {})
    missing, failed, passed = [], [], []
    for role, key in ((QA_ROLES[0], "automation"), (QA_ROLES[1], "manual")):
        result = qa.get(key) if isinstance(qa, dict) else None
        if not isinstance(result, dict):
            missing.append(role)
            continue
        status = str(result.get("status", "")).upper()
        evidence_ok, evidence_reason = _qa_evidence_is_executed(role, result)
        if status == "PASS" and evidence_ok and isinstance(result.get("checks"), list) and result["checks"]:
            passed.append(role)
        elif status == "NOT_APPLICABLE" and evidence_ok:
            passed.append(role)
        else:
            failed.append({"role": role, "status": status or "NOT_REPORTED",
                           "findings": result.get("findings", []), "evidence": result.get("evidence", ""),
                           "evidence_validation": evidence_reason})
    return {
        "status": "PASS" if not missing and not failed else "WAITING_FOR_QA" if missing else "REPAIR_REQUIRED",
        "passed": not missing and not failed, "accepted": passed,
        "missing_reports": missing, "failures": failed,
    }


def build_next_action(task: dict[str, Any]) -> dict[str, Any]:
    """Return the next Engine decision; actual activation/execution remains with the connected AI Agent."""
    host_operations = task.get("host_operations", [])
    failed_host = [item for item in host_operations if str(item.get("status", "")).upper() in {"FAIL", "BLOCKED"}]
    if failed_host:
        latest = failed_host[-1]
        status = "HOST_REPAIR_REQUIRED" if str(latest.get("status")).upper() == "FAIL" else "HOST_BLOCKED"
        return {"status": status, "host_operation": latest, "next_owner": "Connected AI Agent",
                "coordinator": "Intelligent Engine",
                "next_action": "Engine diagnoses the host-level failure and directs the connected AI Agent to perform an authorized corrective host operation; do not route it to a Domain Engineer unless it is proven to be a product-domain defect."}
    engineering = evaluate_engineering_gate(task)
    if engineering["status"] != "PASS":
        return {"status": engineering["status"], "engineering_gate": engineering,
                "next_owner": "Intelligent Engine",
                "next_action": "Collect missing Engineer reports or assign evidence-backed repairs to the responsible Domain Engineer."}
    qa = evaluate_qa_gate(task)
    if qa["status"] != "PASS":
        if qa["status"] == "REPAIR_REQUIRED":
            repairs = []
            for failure in qa["failures"]:
                for finding in failure.get("findings") or []:
                    owner = finding.get("responsible_engineer") or finding.get("owner")
                    if owner in DOMAIN_ENGINEERS and finding.get("evidence") and finding.get("summary"):
                        repairs.append({"engineer": owner, "reported_by": failure["role"],
                                        "summary": finding["summary"], "evidence": finding["evidence"]})
            return {"status": "REPAIR_REQUIRED", "engineering_gate": engineering, "qa_gate": qa,
                    "repair_assignments": repairs, "next_owner": "Intelligent Engine",
                    "next_action": "Assign each evidenced defect to its owning Domain Engineer; after repair and self-test, rerun both relevant QA tracks."}
        return {"status": "WAITING_FOR_QA", "engineering_gate": engineering, "qa_gate": qa,
                "qa_to_activate": qa["missing_reports"], "next_owner": "Intelligent Engine",
                "next_action": "Activate the missing independent QA role(s) and collect their evidence-backed reports."}
    return {"status": "COMPLETED", "engineering_gate": engineering, "qa_gate": qa,
            "next_owner": "Intelligent Engine",
            "next_action": "Generate and display the Task Final Report from the collected evidence."}


def classify_issue(owner: str | None) -> dict[str, str]:
    """Keep host/infrastructure work with the connected AI Agent, not a Domain Engineer."""
    if owner in DOMAIN_ENGINEERS:
        return {"owner_type": "DOMAIN_ENGINEER", "owner": owner}
    return {"owner_type": "CONNECTED_AI_AGENT", "owner": "Connected AI Agent",
            "coordinator": "Intelligent Engine",
            "rule": "Engine diagnoses and directs authorized host operations through the connected AI Agent."}

# --- Core/Decision_engine.py ---
"""Evidence-based workflow gate decisions."""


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

# --- Core/Project_analyzer.py ---
"""Read-only project inventory helpers."""

from pathlib import Path
from typing import Any


def analyze_project(root: str | Path) -> dict[str, Any]:
    project_root = Path(root).expanduser().resolve()
    if not project_root.is_dir():
        raise NotADirectoryError(project_root)
    files: list[str] = []
    directories: list[str] = []
    for item in project_root.iterdir():
        (directories if item.is_dir() else files).append(item.name)
    return {
        "root": str(project_root),
        "directories": sorted(directories),
        "files": sorted(files),
        "analysis_scope": "Top-level read-only inventory; deeper inspection is task-specific.",
    }

# --- Learning_manager.py ---
"""Evidence-gated learning and controlled self-improvement for Intelligent Engine.

Lessons are durable only when tied to verified outcomes. Source/policy changes are
never silently promoted: the connected IDE AI Agent implements an approved proposal,
then regression evidence is required before the proposal is marked promoted.
"""

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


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
