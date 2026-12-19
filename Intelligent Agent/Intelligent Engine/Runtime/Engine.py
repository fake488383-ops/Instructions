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
REPORTS_ROOT = AGENT_ROOT / "Runtime" / "reports"
TASKS_ROOT = AGENT_ROOT / "Runtime" / "tasks"

# The host AI agent remains responsible for workspace execution.
AI_AGENT_NAME = os.getenv("INTELLIGENT_AI_AGENT", "Kilo Code")
# Operational data retention: one fixed 30-day limit.
RETENTION_DAYS = 30
CLEANUP_INTERVAL_HOURS = 24
RUNTIME_ROOT = AGENT_ROOT / "Runtime"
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
ALL_ENGINEERS = DOMAIN_ENGINEERS + QA_ROLES
ASSESSMENT_DECISIONS = {"IMPLEMENT", "NO_ACTION_REQUIRED", "BLOCKED"}
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS"}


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
    if status == "PASS" and not str(report.get("completed_work", "")).strip():
        errors.append("PASS requires a completed_work summary.")
    if status != "IN_PROGRESS":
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
    decisions = task.get("assessment_decisions", {})
    missing_assessments, invalid_assessments, blocked_assessments = [], [], []
    for role in ALL_ENGINEERS:
        item = decisions.get(role) if isinstance(decisions, dict) else None
        if not isinstance(item, dict):
            missing_assessments.append(role)
            continue
        decision = str(item.get("decision", "")).upper()
        if decision not in ASSESSMENT_DECISIONS or not str(item.get("summary", "")).strip() or not str(item.get("evidence", "")).strip():
            invalid_assessments.append({"engineer": role, "decision": decision or "MISSING",
                                        "reason": "A valid decision, domain finding, and evidence are required."})
        elif decision == "BLOCKED":
            blocked_assessments.append({"engineer": role, "reason": item.get("summary"),
                                        "evidence": item.get("evidence")})
    decision_map = decisions if isinstance(decisions, dict) else {}
    unexpected_assessments = [role for role in decision_map if role not in ALL_ENGINEERS]
    expected_owners = [role for role in DOMAIN_ENGINEERS
                       if isinstance(decision_map.get(role), dict)
                       and str(decision_map[role].get("decision", "")).upper() == "IMPLEMENT"]
    assignment_errors = []
    if unexpected_assessments:
        invalid_assessments.extend({"engineer": str(role), "reason": "Unexpected Engineer assessment role."}
                                   for role in unexpected_assessments)
    if not isinstance(selected, list):
        assignment_errors.append({"reason": "selected_engineers must be a list."})
    if not missing_assessments and not invalid_assessments and not blocked_assessments and not assignment_errors and selected != expected_owners:
        assignment_errors.append({"reason": "Implementation owners must exactly match the 25 assessment IMPLEMENT decisions.",
                                  "expected": expected_owners, "selected": selected})
    dispatch_receipts = task.get("dispatch_receipts", {})
    missing_dispatch_receipts = [role for role in ALL_ENGINEERS
                                 if not isinstance(dispatch_receipts, dict)
                                 or not isinstance(dispatch_receipts.get(role), dict)]
    invalid_dispatch_receipts = []
    if not missing_dispatch_receipts:
        receipt_values = [dispatch_receipts[role] for role in ALL_ENGINEERS]
        worker_ids = [item.get("worker_id") for item in receipt_values]
        execution_ids = [item.get("execution_id") for item in receipt_values]
        sessions = {item.get("dispatch_session_id") for item in receipt_values}
        try:
            starts = [datetime.fromisoformat(item.get("started_at", "")) for item in receipt_values]
            finishes = [datetime.fromisoformat(item.get("completed_at", "")) for item in receipt_values]
            overlapping = max(starts) < min(finishes)
        except (TypeError, ValueError):
            overlapping = False
        unexpected_receipts = [role for role in dispatch_receipts if role not in ALL_ENGINEERS]
        if (unexpected_receipts
                or len(set(worker_ids)) != len(ALL_ENGINEERS)
                or any(not str(value or "").strip() for value in worker_ids + execution_ids)
                or len(set(execution_ids)) != len(ALL_ENGINEERS)
                or len(sessions) != 1 or not next(iter(sessions), None)
                or not overlapping
                or any(stamp.tzinfo is None for stamp in starts + finishes)
                or any(not str(item.get("evidence_ref", "")).strip() for item in receipt_values)
                or any(item.get("verification_status") != "VERIFIED_BY_TRUSTED_ADAPTER" for item in receipt_values)):
            invalid_dispatch_receipts.append("25 unique workers/executions, one session, overlapping timestamps, evidence references, and trusted IDE/provider attestation for every receipt are required. Caller-supplied IDs/timestamps are not proof.")
    if not missing_assessments and not invalid_assessments and not blocked_assessments and not assignment_errors and (missing_dispatch_receipts or invalid_dispatch_receipts):
        return {"status": "DISPATCH_RECEIPTS_REQUIRED" if missing_dispatch_receipts else "DISPATCH_RECEIPTS_INVALID",
                "passed": False, "selected": selected, "expected_owners": expected_owners,
                "assessment_count": len(decisions), "missing_assessments": [],
                "invalid_assessments": [], "blocked_assessments": [],
                "assignment_errors": [], "missing_dispatch_receipts": missing_dispatch_receipts,
                "invalid_dispatch_receipts": invalid_dispatch_receipts, "missing_reports": [],
                "unresolved_reports": [], "accepted": [], "reporting_owner": "Intelligent Agent"}
    domain_preflight = task.get("domain_preflight", {})
    missing_preflight = [role for role in selected if not isinstance(domain_preflight, dict) or not isinstance(domain_preflight.get(role), dict)]
    blocked_preflight = [role for role in selected if isinstance(domain_preflight, dict) and isinstance(domain_preflight.get(role), dict) and str(domain_preflight[role].get("status", "")).upper() != "READY"]
    incomplete_preflight = [
        role for role in selected
        if isinstance(domain_preflight, dict) and isinstance(domain_preflight.get(role), dict)
        and any(not isinstance(domain_preflight[role].get(key), dict) or not domain_preflight[role].get(key)
                for key in ("capabilities", "permission_scopes", "domain_permissions", "host_tools"))
    ]
    blocked_preflight = sorted(set(blocked_preflight + incomplete_preflight))
    if not missing_assessments and not invalid_assessments and not blocked_assessments and not assignment_errors and (missing_preflight or blocked_preflight):
        return {"status": "PREFLIGHT_REQUIRED" if missing_preflight else "PREFLIGHT_BLOCKED", "passed": False, "selected": selected, "expected_owners": expected_owners, "assessment_count": len(decisions), "missing_assessments": [], "invalid_assessments": [], "blocked_assessments": [], "assignment_errors": [], "missing_preflight": missing_preflight, "blocked_preflight": blocked_preflight, "missing_reports": [], "unresolved_reports": [], "accepted": [], "reporting_owner": "Intelligent Agent"}
    if missing_assessments or invalid_assessments or blocked_assessments or assignment_errors:
        if missing_assessments:
            status = "WAITING_FOR_ASSESSMENTS"
        elif blocked_assessments:
            status = "ASSESSMENT_BLOCKED"
        else:
            status = "ASSESSMENT_INVALID"
        return {
            "status": status, "passed": False, "selected": selected, "expected_owners": expected_owners,
            "assessment_count": len(decisions) if isinstance(decisions, dict) else 0,
            "missing_assessments": missing_assessments, "invalid_assessments": invalid_assessments,
            "blocked_assessments": blocked_assessments, "assignment_errors": assignment_errors,
            "missing_reports": [], "unresolved_reports": [], "accepted": [],
            "reporting_owner": "Intelligent Agent",
        }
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
        elif str(report.get("status", "")).upper() == "PASS":
            accepted.append(role)
        else:
            unresolved.append({"engineer": role, "status": report.get("status"),
                               "evidence": report.get("evidence", [])})
    passed = not missing and not unresolved
    return {
        "status": "PASS" if passed else "WAITING_FOR_ENGINEERS" if missing else "REPAIR_REQUIRED",
        "passed": passed, "selected": selected, "accepted": accepted,
        "assessment_count": len(ALL_ENGINEERS), "assessment_decisions": decisions,
        "missing_assessments": [], "missing_reports": missing, "unresolved_reports": unresolved,
        "reporting_owner": "Intelligent Agent",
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
                "coordinator": "Intelligent Agent",
                "next_action": "Intelligent Agent diagnoses and coordinates the host-level recovery through authorized MCP operations by the connected AI Agent. Intelligent Engine independently audits the evidence; do not route it to a Domain Engineer unless it is proven to be a product-domain defect."}
    engineering = evaluate_engineering_gate(task)
    if engineering["status"] != "PASS":
        return {"status": engineering["status"], "engineering_gate": engineering,
                "next_owner": "Intelligent Agent",
                "next_action": "Collect missing 25-role assessments or dispatch receipts, complete each IMPLEMENT owner's capability/permission/host-tool preflight, or assign evidence-backed repairs to the responsible Domain Engineer. Do not permit implementation while any gate is missing or blocked."}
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
                    "repair_assignments": repairs, "next_owner": "Intelligent Agent",
                    "next_action": "Assign each evidenced defect to its owning Domain Engineer; after repair and self-test, rerun both relevant QA tracks."}
        return {"status": "WAITING_FOR_QA", "engineering_gate": engineering, "qa_gate": qa,
                "qa_to_activate": qa["missing_reports"], "next_owner": "Intelligent Agent",
                "next_action": "Activate the missing independent QA role(s) and collect their evidence-backed reports."}
    return {"status": "COMPLETED", "engineering_gate": engineering, "qa_gate": qa,
            "next_owner": "Intelligent Agent",
            "next_action": "Generate and display the Task Final Report from the collected evidence."}


def classify_issue(owner: str | None) -> dict[str, str]:
    """Keep host/infrastructure work with the connected AI Agent, not a Domain Engineer."""
    if owner in DOMAIN_ENGINEERS:
        return {"owner_type": "DOMAIN_ENGINEER", "owner": owner}
    return {"owner_type": "CONNECTED_AI_AGENT", "owner": "Connected AI Agent",
            "coordinator": "Intelligent Agent",
            "rule": "Intelligent Agent diagnoses and coordinates authorized host operations through the connected AI Agent; Intelligent Engine independently audits the evidence and governance."}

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
            "next_owner": "Intelligent Agent coordinates the authorized implementation through the connected IDE AI Agent"}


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


# --- Lifecycle_manager.py ---
"""Safe 30-day cleanup for Intelligent Agent-managed runtime data.

This module deliberately refuses paths outside the configured runtime root and
never follows symlinks. Tool uninstall decisions are handled separately by
Intelligent Engine after checking tool ownership, dependencies, active tasks,
and shared QA usage; this module never uninstalls software.
"""
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
import os
import json

@dataclass
class CleanupResult:
    scanned: int
    deleted: int
    reclaimed_bytes: int
    retained_recent: int
    errors: list[str]


def _is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve(strict=False).relative_to(root.resolve(strict=False))
        return True
    except ValueError:
        return False


def _closed_task_is_expired(path: Path, cutoff: float) -> bool:
    """Only expire task records with explicit closed status and closure timestamp."""
    if path.suffix.lower() != ".json":
        return False
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        status = str(payload.get("status", "")).upper()
        closed_at = payload.get("closed_at") or payload.get("completed_at")
        if status not in {"COMPLETED", "CLOSED"} or not closed_at:
            return False
        closed = datetime.fromisoformat(closed_at)
        if closed.tzinfo is None:
            closed = closed.replace(tzinfo=timezone.utc)
        return closed.timestamp() <= cutoff
    except (OSError, ValueError, TypeError, AttributeError):
        return False


def cleanup_expired_runtime_data(now: datetime | None = None) -> CleanupResult:
    """Delete files older than 30 days from approved runtime data directories."""
    now = now or datetime.now(timezone.utc)
    cutoff = now.timestamp() - timedelta(days=RETENTION_DAYS).total_seconds()
    allowed_roots = (REPORTS_ROOT, TASKS_ROOT, TEMP_ROOT, LOGS_ROOT, ARTIFACTS_ROOT)
    result = CleanupResult(0, 0, 0, 0, [])

    runtime_root = RUNTIME_ROOT.resolve(strict=False)
    if not _is_within(runtime_root, AGENT_ROOT):
        result.errors.append("Configured runtime root is outside Intelligent Engine.")
        return result

    for configured_root in allowed_roots:
        root = configured_root.resolve(strict=False)
        if not _is_within(root, runtime_root):
            result.errors.append(f"Refused out-of-scope cleanup root: {configured_root}")
            continue
        if not root.exists() or root.is_symlink():
            continue
        for current, dirs, files in os.walk(root, topdown=True, followlinks=False):
            current_path = Path(current)
            dirs[:] = [d for d in dirs if not (current_path / d).is_symlink()]
            for filename in files:
                path = current_path / filename
                result.scanned += 1
                try:
                    if path.is_symlink() or not path.is_file():
                        continue
                    stat = path.stat(follow_symlinks=False)
                    expired = _closed_task_is_expired(path, cutoff) if root == TASKS_ROOT.resolve(strict=False) else stat.st_mtime <= cutoff
                    if expired:
                        size = stat.st_size
                        path.unlink()
                        result.deleted += 1
                        result.reclaimed_bytes += size
                    else:
                        result.retained_recent += 1
                except OSError as exc:
                    result.errors.append(f"{path}: {exc}")
    return result


CLEANUP_STATE_PATH = RUNTIME_ROOT / "lifecycle" / "cleanup_state.json"


def run_due_cleanup(now: datetime | None = None, *, force: bool = False) -> dict:
    """Run cleanup at Engine startup/workflow entry when the 24-hour interval is due.

    This is an in-process due check, not an OS background scheduler. It runs when
    Intelligent Engine is invoked; it cannot run while the host/Engine is stopped.
    """
    current = now or datetime.now(timezone.utc)
    state: dict = {}
    try:
        loaded = json.loads(CLEANUP_STATE_PATH.read_text(encoding="utf-8"))
        if isinstance(loaded, dict):
            state = loaded
    except (OSError, ValueError, TypeError):
        state = {}

    last_success = state.get("last_successful_run_at")
    if not force and last_success:
        try:
            previous = datetime.fromisoformat(last_success)
            if previous.tzinfo is None:
                previous = previous.replace(tzinfo=timezone.utc)
            if current - previous < timedelta(hours=CLEANUP_INTERVAL_HOURS):
                return {
                    "status": "NOT_DUE",
                    "next_interval_hours": CLEANUP_INTERVAL_HOURS,
                    "last_successful_run_at": last_success,
                    "tool_cleanup_candidates": unused_tool_candidates(now=current),
                    "tool_cleanup_retention_days": UNUSED_TOOL_RETENTION_DAYS,
                }
        except (TypeError, ValueError):
            pass

    result = cleanup_expired_runtime_data(current)
    state["last_attempt_at"] = current.astimezone(timezone.utc).isoformat()
    if not result.errors:
        state["last_successful_run_at"] = state["last_attempt_at"]
    state["last_result"] = asdict(result)
    CLEANUP_STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary = CLEANUP_STATE_PATH.with_suffix(".tmp")
    temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, CLEANUP_STATE_PATH)
    return {
        "status": "PASS" if not result.errors else "PARTIAL",
        "result": asdict(result),
        "last_successful_run_at": state.get("last_successful_run_at"),
        "tool_cleanup_candidates": unused_tool_candidates(now=current),
        "tool_cleanup_retention_days": UNUSED_TOOL_RETENTION_DAYS,
        "execution_scope": "Engine startup/workflow entry only; no background run while Engine is stopped. The connected AI Agent must invoke the MCP cleanup capability with live safety-check results.",
    }

# --- Planner.py ---
"""Prompt-to-plan boundary; detailed reasoning is supplied by the connected AI agent."""
from typing import Any



def create_plan(prompt: str) -> dict[str, Any]:
    clean_prompt = prompt.strip()
    if not clean_prompt:
        raise ValueError("Prompt must not be empty.")

    task = create_task(clean_prompt)
    return {
        "task": task,
        "planning_status": "REQUESTED",
        "required_decisions": [
            "Analyze the existing project and user acceptance criteria",
            "Choose architecture and exact file locations before editing",
            "Assess all 25 Engineer profiles in canonical order; select only domain-relevant Engineers for implementation",
            "Identify required tools and verify them before installation",
            "Define automated and practical QA acceptance checks",
            "Define completion evidence and final report contents",
        ],
        "note": (
            "This module records the planning request. Full AI reasoning and plan refinement "
            "must be performed by the connected AI Agent; no model/API is assumed here."
        ),
    }

# --- Qa_manager.py ---
"""Validate selected Engineer self-tests and the two independent final-QA outcomes."""

QA_ROLES = ("QA Automation Engineer", "QA Testing Engineer")


def engineer_self_test_gate(engineer_results):
    """Gate final QA on only the domain Engineers selected for this task."""
    if not isinstance(engineer_results, list) or not engineer_results:
        return {
            "status": "BLOCKED",
            "ready_for_final_qa": False,
            "results": [],
            "reason": "No selected domain Engineer self-test results were supplied.",
        }

    failures = []
    normalized = []
    seen = set()
    for item in engineer_results:
        if not isinstance(item, dict) or not item.get("engineer"):
            failures.append("Malformed Engineer result")
            continue
        role = item["engineer"]
        if role in seen:
            failures.append(f"{role}: duplicate Engineer result")
            continue
        seen.add(role)
        status = str(item.get("status", "NOT_REPORTED")).upper()
        self_test = item.get("self_test")
        if status == "PASS":
            valid = (
                isinstance(self_test, dict)
                and str(self_test.get("outcome", "")).upper() == "PASS"
                and isinstance(self_test.get("checks"), list)
                and bool(self_test["checks"])
                and isinstance(self_test.get("evidence"), list)
                and bool(self_test["evidence"])
            )
            if not valid:
                failures.append(f"{role}: PASS missing valid self_test checks/evidence")
        elif status == "NO_CHANGE" and isinstance(item.get("rationale"), str) and item["rationale"].strip():
            pass
        else:
            failures.append(f"{role}: self-test status is {status}")

        normalized.append({"engineer": role, "status": status, "self_test": self_test or {}})

    return {
        "status": "PASS" if not failures else "BLOCKED",
        "ready_for_final_qa": not failures,
        "results": normalized,
        "failures": failures,
        "reason": "All selected Engineers passed self-verification or recorded justified NO_CHANGE."
        if not failures else "Final QA must not start until every selected Engineer self-test is resolved.",
    }


def _validate_final_qa(result, role):
    if not isinstance(result, dict):
        return False
    qa = result.get("final_qa")
    expected_kind = (
        "AUTOMATED_FINAL_QA" if role == "QA Automation Engineer" else "MANUAL_FINAL_QA"
    )
    if not isinstance(qa, dict) or qa.get("kind") != expected_kind:
        return False

    result_status = str(result.get("status", "")).upper()
    outcome = str(qa.get("outcome", "")).upper()
    evidence = qa.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        return False

    if result_status == "NOT_APPLICABLE" and outcome == "NOT_APPLICABLE":
        reason = qa.get("reason") or result.get("reason")
        return isinstance(reason, str) and bool(reason.strip())

    return (
        result_status == "PASS"
        and outcome == "PASS"
        and isinstance(qa.get("checks"), list)
        and bool(qa["checks"])
    )


DOMAIN_ENGINEERS = (
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
)


def build_repair_plan(qa_results):
    """Convert QA findings into evidence-backed repair recommendations for Intelligent Agent; Engine does not dispatch Engineers."""
    assignments = {}
    unresolved = []
    qa_failures_without_findings = []

    for qa_role in QA_ROLES:
        result = qa_results.get(qa_role) if isinstance(qa_results, dict) else None
        result_status = str(result.get("status", "NOT_REPORTED")).upper() if isinstance(result, dict) else "NOT_REPORTED"
        final_qa = result.get("final_qa", {}) if isinstance(result, dict) else {}
        findings = final_qa.get("findings", []) if isinstance(final_qa, dict) else []
        if result_status == "FAIL" and not findings:
            qa_failures_without_findings.append(qa_role)
        elif result_status not in {"PASS", "NOT_APPLICABLE", "FAIL"}:
            unresolved.append({"qa_role": qa_role, "reason": f"QA outcome is {result_status}; resolve the QA blocker before repair planning."})
        if findings and result_status != "FAIL":
            unresolved.append({"qa_role": qa_role, "reason": "Structured defects were supplied without a FAIL QA outcome."})
            continue
        for index, finding in enumerate(findings):
            if not isinstance(finding, dict):
                unresolved.append({"qa_role": qa_role, "finding": index, "reason": "Malformed finding"})
                continue
            owner = finding.get("responsible_engineer") or finding.get("owner")
            evidence = finding.get("evidence")
            summary = finding.get("summary") or finding.get("description")
            if owner not in DOMAIN_ENGINEERS or not summary or not evidence:
                unresolved.append({
                    "qa_role": qa_role,
                    "finding_id": finding.get("id", index),
                    "reason": "Finding requires a valid Domain Engineer owner, summary, and evidence.",
                })
                continue
            assignments.setdefault(owner, []).append({
                "id": finding.get("id", f"{qa_role}-{index + 1}"),
                "reported_by": qa_role,
                "summary": summary,
                "evidence": evidence,
            })

    if unresolved or qa_failures_without_findings:
        status = "BLOCKED"
    elif assignments:
        status = "REPAIR_REQUIRED"
    else:
        status = "NO_REPAIR_REQUIRED"

    return {
        "status": status,
        "assignments": assignments,
        "unresolved_findings": unresolved,
        "qa_failures_without_structured_findings": qa_failures_without_findings,
        "decision_owner": "Intelligent Engine",
        "qa_retest_roles_after_repairs": list(QA_ROLES) if assignments and not unresolved else [],
        "rule": "QA Engineers submit findings to Intelligent Agent. Intelligent Engine independently validates finding evidence and ownership; Intelligent Agent dispatches the fix to the responsible Domain Engineer.",
    }


def build_retest_plan(repair_results, required_engineers=None):
    """Require every assigned Domain Engineer fix before reactivating both QA roles."""
    if not isinstance(repair_results, list) or not repair_results:
        return {"status": "BLOCKED", "reason": "No Domain Engineer repair results were supplied.", "qa_roles": []}

    unresolved = []
    completed_engineers = set()
    for item in repair_results:
        if not isinstance(item, dict) or item.get("engineer") not in DOMAIN_ENGINEERS:
            unresolved.append("Malformed repair result or unknown Domain Engineer.")
            continue
        engineer = item["engineer"]
        if str(item.get("status", "")).upper() != "PASS" or not str(item.get("evidence", "")).strip():
            unresolved.append(f"{engineer}: fix is not evidence-backed PASS.")
        else:
            completed_engineers.add(engineer)
    missing_engineers = set(required_engineers or []) - completed_engineers
    unresolved.extend(f"{engineer}: assigned repair result is missing." for engineer in sorted(missing_engineers))

    return {
        "status": "READY_FOR_QA_RETEST" if not unresolved else "REPAIR_STILL_REQUIRED",
        "qa_roles": list(QA_ROLES) if not unresolved else [],
        "unresolved_repairs": unresolved,
        "decision_owner": "Intelligent Engine",
        "rule": "After all assigned Engineers pass their own fix checks, reactivate QA Automation Engineer and QA Testing Engineer for independent retesting.",
    }


def qa_gate(engineer_results, automation_result, manual_result):
    self_test = engineer_self_test_gate(engineer_results)
    if not self_test["ready_for_final_qa"]:
        return {
            "status": self_test["status"],
            "ready_for_final_qa": False,
            "engineer_self_test": self_test,
            "results": {
                "QA Automation Engineer": automation_result,
                "QA Testing Engineer": manual_result,
            },
            "rule": "Final QA is gated until every selected domain Engineer provides passing self-tests or justified NO_CHANGE.",
        }

    results = {
        "QA Automation Engineer": automation_result,
        "QA Testing Engineer": manual_result,
    }
    valid = {
        "QA Automation Engineer": _validate_final_qa(automation_result, "QA Automation Engineer"),
        "QA Testing Engineer": _validate_final_qa(manual_result, "QA Testing Engineer"),
    }
    statuses = [
        str(item.get("status", "NOT_REPORTED")).upper()
        if isinstance(item, dict) else "NOT_REPORTED"
        for item in results.values()
    ]
    if all(valid.values()):
        overall = "PASS"
    elif any(status == "FAIL" for status in statuses):
        overall = "FAIL"
    else:
        overall = "BLOCKED"
    repair_plan = build_repair_plan(results) if overall == "FAIL" else None
    return {
        "status": overall,
        "ready_for_final_qa": True,
        "engineer_self_test": self_test,
        "results": results,
        "validation": valid,
        "repair_plan": repair_plan,
        "rule": "Both dedicated QA roles must provide independent evidence-backed PASS or justified NOT_APPLICABLE outcomes. Intelligent Agent routes QA findings to the responsible Domain Engineer and coordinates retesting; Intelligent Engine independently audits evidence and QA gates.",
    }

# --- Readiness_manager.py ---
"""Evidence-based initial readiness evaluation owned by Intelligent Engine."""
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ENGINEER_NAMES = [
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
    "QA Automation Engineer", "QA Testing Engineer",
]

REQUIRED_RUNTIME_CHECKS = (
    "intelligent_engine_startup",
    "live_agent_task_round_trip",
    "tool_discovery_and_invocation",
    "all_25_engineer_assessments",
    "qa_automation",
    "qa_testing",
    "task_state_persistence",
    "host_permission_enforcement",
    "project_root_cleanliness_and_path_containment",
    "desktop_application_launch_and_gui_smoke_test",
)



def _recorded_at_or_after(item: Any, field: str, baseline: datetime) -> bool:
    if not isinstance(item, dict):
        return False
    try:
        recorded = datetime.fromisoformat(item[field])
        if recorded.tzinfo is None:
            recorded = recorded.replace(tzinfo=timezone.utc)
        return recorded >= baseline
    except (KeyError, TypeError, ValueError):
        return False


def _valid_engineer_activation(role: str, item: Any) -> bool:
    """Reject generic PASS labels; require a unique, role-specific activation record."""
    if not isinstance(item, dict) or item.get("status") != "PASS":
        return False
    try:
        evidence = json.loads(str(item.get("evidence", "")))
    except (TypeError, ValueError):
        return False
    if not isinstance(evidence, dict) or evidence.get("role") != role or evidence.get("result") != "PASS":
        return False
    if not str(evidence.get("execution_id", "")).strip() or not str(evidence.get("activation", "")).strip():
        return False
    implementation = evidence.get("implementation_status")
    readiness = evidence.get("domain_readiness")
    test_status = evidence.get("domain_test_status")
    if implementation not in {"PRESENT", "NOT_PRESENT", "PARTIAL"}:
        return False
    if readiness not in {"READY", "READY_WITH_CONDITIONS", "NOT_READY"}:
        return False
    if test_status not in {"PASS", "NOT_APPLICABLE", "FAIL", "BLOCKED", "NOT_TESTED"}:
        return False
    if not isinstance(evidence.get("domain_state"), str) or not evidence["domain_state"].strip():
        return False
    actions, checks = evidence.get("actions"), evidence.get("checks")
    return (
        isinstance(actions, list) and bool(actions) and all(isinstance(x, str) and x.strip() for x in actions)
        and isinstance(checks, list) and bool(checks)
        and all(isinstance(x, dict) and str(x.get("name", "")).strip()
                and x.get("result") == "PASS" and str(x.get("evidence", "")).strip() for x in checks)
    )


def evaluate_readiness(session: dict[str, Any]) -> dict[str, Any]:
    """Evaluate raw MCP evidence; missing, NO_CHANGE, stale, or failed checks block Ready."""
    audit = session.get("local_audit")
    connection = session.get("agent_connection")
    engineer_checks = session.get("engineer_checks") or {}
    runtime_checks = session.get("runtime_checks") or {}
    recorded_roles = [role for role in engineer_checks if role in ENGINEER_NAMES]
    try:
        recorded_order = sorted(
            recorded_roles,
            key=lambda role: datetime.fromisoformat(engineer_checks[role]["recorded_at"]),
        )
        engineer_order_valid = (
            len(recorded_roles) == len(engineer_checks)
            and recorded_order == [role for role in ENGINEER_NAMES if role in engineer_checks]
        )
    except (KeyError, TypeError, ValueError):
        recorded_order = []
        engineer_order_valid = False
    try:
        handshake_at = datetime.fromisoformat(connection["verified_at"])
        if handshake_at.tzinfo is None:
            handshake_at = handshake_at.replace(tzinfo=timezone.utc)
    except (KeyError, TypeError, ValueError):
        handshake_at = None

    activation_ids = []
    for role in ENGINEER_NAMES:
        item = engineer_checks.get(role)
        if _valid_engineer_activation(role, item):
            try:
                activation_ids.append(json.loads(item["evidence"])["execution_id"])
            except (TypeError, ValueError, KeyError):
                pass
    unique_activation_ids = len(activation_ids) == len(set(activation_ids))
    passed_engineers = [
        role for role in ENGINEER_NAMES
        if handshake_at is not None
        and _valid_engineer_activation(role, engineer_checks.get(role))
        and unique_activation_ids
        and _recorded_at_or_after(engineer_checks[role], "recorded_at", handshake_at)
    ]
    missing_engineers = [role for role in ENGINEER_NAMES if role not in passed_engineers]

    # Activation is deliberately separate from domain readiness and test applicability.
    # A role can activate successfully while its project component is absent; that absence
    # must still block Development Ready unless the relevant test is evidence-backed N/A.
    domain_ready_roles = []
    domain_blocked_roles = []
    for role in ENGINEER_NAMES:
        item = engineer_checks.get(role)
        if role not in passed_engineers or not isinstance(item, dict):
            domain_blocked_roles.append(role)
            continue
        try:
            details = json.loads(str(item.get("evidence", "")))
        except (TypeError, ValueError):
            details = {}
        readiness = details.get("domain_readiness") if isinstance(details, dict) else None
        test_status = details.get("domain_test_status") if isinstance(details, dict) else None
        test_valid = test_status == "PASS"
        if test_status == "NOT_APPLICABLE" and isinstance(details, dict):
            test_valid = (
                bool(str(details.get("test_not_applicable_reason", "")).strip())
                and bool(details.get("discovery_evidence"))
            )
        if readiness in {"READY", "READY_WITH_CONDITIONS"} and test_valid:
            domain_ready_roles.append(role)
        else:
            domain_blocked_roles.append(role)

    passed_runtime = []
    missing_runtime = []
    for name in REQUIRED_RUNTIME_CHECKS:
        item = runtime_checks.get(name)
        status = item.get("status") if isinstance(item, dict) else None
        evidence = str(item.get("evidence", "")).strip() if isinstance(item, dict) else ""
        valid = handshake_at is not None and status in {"PASS", "NOT_APPLICABLE"} and bool(evidence) and _recorded_at_or_after(item, "recorded_at", handshake_at)
        if name in {"qa_automation", "qa_testing"} and valid:
            try:
                details = json.loads(evidence)
            except (TypeError, ValueError):
                details = {}
            if not isinstance(details, dict):
                details = {}
            if status == "NOT_APPLICABLE":
                valid = (details.get("not_applicable") is True
                         and bool(str(details.get("reason", "")).strip())
                         and bool(details.get("discovery_evidence")))
            elif name == "qa_automation":
                commands = details.get("commands")
                valid = isinstance(commands, list) and bool(commands) and all(
                    isinstance(command, dict) and str(command.get("command", "")).strip()
                    and str(command.get("working_directory", "")).strip()
                    and command.get("exit_code") == 0 and isinstance(command.get("passed"), int)
                    and command.get("passed") > 0 and command.get("failed") == 0
                    and str(command.get("output", "")).strip()
                    for command in commands
                )
            else:
                launch = details.get("launch")
                interactions = details.get("interactions")
                valid = (isinstance(launch, dict) and launch.get("attempted") is True
                         and launch.get("result") == "PASS" and bool(launch.get("artifact_path"))
                         and isinstance(launch.get("pid"), int) and launch.get("pid") > 0
                         and isinstance(interactions, list) and bool(interactions)
                         and all(isinstance(test, dict) and str(test.get("action", "")).strip()
                                 and test.get("result") == "PASS" and str(test.get("evidence", "")).strip()
                                 for test in interactions))
        if name not in {"qa_automation", "qa_testing", "desktop_application_launch_and_gui_smoke_test"} and valid:
            try:
                details = json.loads(evidence)
            except (TypeError, ValueError):
                details = {}
            valid = (isinstance(details, dict) and str(details.get("action", "")).strip()
                     and details.get("result") == "PASS" and str(details.get("evidence", "")).strip())
        if name == "desktop_application_launch_and_gui_smoke_test" and status == "PASS":
            try:
                details = json.loads(evidence)
            except (TypeError, ValueError):
                details = {}
            launch = details.get("launch") if isinstance(details, dict) else None
            interactions = details.get("interactions") if isinstance(details, dict) else None
            valid = (valid and isinstance(launch, dict) and launch.get("attempted") is True
                     and launch.get("result") == "PASS" and bool(launch.get("artifact_path"))
                     and isinstance(launch.get("pid"), int) and launch.get("pid") > 0
                     and isinstance(interactions, list) and bool(interactions)
                     and all(isinstance(test, dict) and str(test.get("action", "")).strip()
                             and test.get("result") == "PASS" and str(test.get("evidence", "")).strip()
                             for test in interactions))
        if name == "desktop_application_launch_and_gui_smoke_test" and status == "NOT_APPLICABLE":
            try:
                details = json.loads(evidence)
            except (TypeError, ValueError):
                details = {}
            valid = bool(details.get("not_applicable") is True and details.get("discovery_evidence")) and handshake_at is not None and _recorded_at_or_after(item, "recorded_at", handshake_at)
        if valid:
            passed_runtime.append(name)
        else:
            missing_runtime.append(name)

    audit_pass = (
        handshake_at is not None
        and isinstance(audit, dict)
        and audit.get("status") == "PASS"
        and _recorded_at_or_after(audit, "checked_at", handshake_at)
    )
    connection_pass = (
        isinstance(connection, dict)
        and connection.get("status") == "PASS"
        and bool(str(connection.get("client_name", "")).strip())
        and handshake_at is not None
    )
    ready = (audit_pass and connection_pass and engineer_order_valid
             and len(passed_engineers) == len(ENGINEER_NAMES)
             and len(domain_ready_roles) == len(ENGINEER_NAMES)
             and not missing_runtime)

    return {
        "status": "READY_FOR_DEVELOPMENT" if ready else "VERIFICATION_INCOMPLETE",
        "development_ready": ready,
        "local_audit_status": audit.get("status", "NOT_RUN") if isinstance(audit, dict) else "NOT_RUN",
        "ide_agent_mcp_connection": "PASS" if connection_pass else "NOT_VERIFIED",
        "engineer_domain_readiness": {
            "ready": len(domain_ready_roles),
            "required": len(ENGINEER_NAMES),
            "blocked_or_incomplete": domain_blocked_roles,
        },
        "engineers": {
            "required": len(ENGINEER_NAMES),
            "passed": len(passed_engineers),
            "order_valid": engineer_order_valid,
            "recorded_order": recorded_order,
            "missing_or_failed": missing_engineers,
            "records": [engineer_checks[r] for r in ENGINEER_NAMES if r in engineer_checks],
        },
        "runtime_checks": {
            "required": len(REQUIRED_RUNTIME_CHECKS),
            "passed": len(passed_runtime),
            "missing_or_failed": missing_runtime,
            "records": [runtime_checks[n] for n in REQUIRED_RUNTIME_CHECKS if n in runtime_checks],
        },
        "note": "Development Ready requires a live MCP handshake followed by a fresh local audit, all 25 unique role-specific Engineer activation records in canonical order, and every mandatory runtime check with structured execution evidence. Generic PASS labels, duplicate activation IDs, prose-only QA claims and stale records do not count. QA tool installation is task-driven, not a readiness baseline.",
    }


def load_readiness_evidence(session_path: Path | None = None) -> dict[str, Any]:
    """Load the MCP gateway's raw session evidence without modifying it."""
    path = session_path or (MCP_SERVER_ROOT / "Runtime" / "session.json")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def evaluate_readiness_from_file(session_path: Path | None = None) -> dict[str, Any]:
    """Load and evaluate the latest persisted MCP readiness evidence."""
    return evaluate_readiness(load_readiness_evidence(session_path))

# --- Report_manager.py ---
"""Build and render a truthful CLI Task Final Report from recorded evidence.

This module returns report content only. It never creates or writes a report file.
"""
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
        ("All 25 Engineer Assessment Decisions", report.get("assessment_decisions", {})),
        ("Implementation Contributors", report.get("selected_engineers", [])),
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
    lines.extend(["", "## All 25 Engineer Assessment Decisions", "",
                  "| Engineer | Decision | Findings |", "|---|---|---|"])
    decisions = report.get("assessment_decisions", {})
    for role in ALL_ENGINEERS:
        item = decisions.get(role, {}) if isinstance(decisions, dict) else {}
        decision = item.get("decision", "NOT_REPORTED") if isinstance(item, dict) else "NOT_REPORTED"
        finding = item.get("summary", "") if isinstance(item, dict) else ""
        lines.append(f"| {role} | {decision} | {_cell(finding)} |")
    lines.extend(["", "## Implementation Contributors", ""])
    owners = report.get("selected_engineers", [])
    lines.extend([f"- {name}" for name in owners] if owners else ["- None"])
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
        "assessment_decisions": task.get("assessment_decisions", {}),
        "selected_engineers": task.get("selected_engineers", []),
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

# --- Managed_dependencies.py ---
"""Intelligent Engine-side policy and usage metadata for managed tools.

Task-required managed Python packages are stored directly under Intelligent Agent/Tool Manager/. This module evaluates usage metadata and cleanup eligibility; the connected MCP host capability performs verified installation/removal.
"""
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

MANAGED_DEPENDENCIES_ROOT = "Intelligent Agent/Tool Manager"
ENGINE_ROOT = Path(__file__).resolve().parent.parent
TOOL_USAGE_PATH = ENGINE_ROOT / "Runtime" / "tool_usage.json"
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
    previous = data.get(tool_name, {})
    data[tool_name] = {
        **previous,
        "tool_name": tool_name,
        "owner": previous.get("owner", owner),
        "install_path": install_path,
        "install_scope": install_scope,
        "version": version,
        "task_id": task_id,
        "verification_evidence": verification_evidence,
        "consumers": sorted(set(previous.get("consumers", [])) | set(consumers or [])),
        "dependencies": sorted(set(previous.get("dependencies", [])) | set(dependencies or [])),
        "installed_at": previous.get("installed_at", timestamp),
        "last_used_at": timestamp,
        "usage_count": int(previous.get("usage_count", 0)) + 1,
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
        "installation_owner": "Requesting Domain Engineer via connected IDE AI Agent and authorized MCP capability",
        "managed_root": MANAGED_DEPENDENCIES_ROOT,
        "policy": [
            "Check existing host and shared installations before installing",
            "Reuse compatible tools and avoid duplicate installations",
            "An Engineer requests only task-required missing tools; Intelligent Agent coordinates installation through the authorized MCP capability directly inside Tool Manager",
            "Intelligent Agent coordinates tool discovery and task-scoped installation; the responsible Engineer performs authorized installation, while Intelligent Engine verifies policy compliance and evidence",
            "Tool Manager is the single flat shared storage location; the MCP host capability installs task-required Python packages directly inside it",
            "Validate domain relevance, compatibility, dependencies, security, licensing, permissions, and sharing scope",
            "Require Owner approval for paid subscriptions, license purchases, credentials, and high-risk or system-wide changes unless already explicitly authorized",
            "Record installation metadata, and update last-used timestamp after every actual managed-tool invocation through record_managed_tool_usage",
            "After 30 days without recorded use, remove a managed package automatically only when the MCP host cleanup operation verifies no active task/consumer, rollback need, task requirement, project manifest reference, or dependent package",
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

# --- Workflow.py ---
"""Top-level workflow entry point and fast-execution policy for Intelligent Engine."""
from typing import Any




import json


def _readiness_recovery_contract() -> dict[str, Any]:
    """Define the Intelligent Agent-coordinated repair/retest loop and Engine audit gates for initial readiness failures."""
    return {
        "recovery_owner": "Intelligent Agent",
        "execution_owner": "Connected IDE AI Agent through existing MCP host capabilities",
        "qa_reporting_owner": "QA Automation and QA Testing report findings to Intelligent Agent; Intelligent Engine audits their evidence",
        "policy": [
            "Do not stop at the first fixable build, EXE launch, startup, GUI, or E2E failure.",
            "Capture the exact command, build configuration, artifact path, exit code, error output, and reproducible steps before changing anything.",
            "Classify the cause and route the repair to the responsible Domain Engineer; use the narrowest owner and do not make QA Engineers repair product code outside their domains.",
            "For application build or EXE launch defects, assign the responsible product Engineer (for example Backend, Frontend, Cross-Platform, Release, or Architecture) based on evidence; do not assume the owner before diagnosis.",
            "The assigned Engineer fixes the defect, rebuilds the affected Debug or Release target when applicable, and performs a domain self-test.",
            "QA Testing Engineer independently repeats the failed launch and affected manual/E2E checks after the repair.",
            "If a retest exposes another fixable defect, create a new evidence-backed assignment and repeat the repair/retest cycle.",
            "Run relevant QA Automation regression checks after each repair; repeat both QA tracks for the affected acceptance criteria before closing the defect.",
            "Do not repeat an unchanged failed command. Diagnose first, then change code, configuration, build settings, or the test environment as justified by evidence.",
            "Continue until every mandatory applicable check passes. If progress genuinely requires unavailable hardware, credentials, permission, external service, or user-only action, record the exact blocker and continue all independent checks.",
            "Never mark a fixable software/build/launch defect as BLOCKED merely because the first attempt failed. Use FAIL for a reproduced defect under repair; reserve BLOCKED for a genuine external limitation.",
            "Never claim Development Ready while any required check is FAIL, BLOCKED, missing, stale, or lacks evidence.",
            "Engineers and both QA roles submit structured evidence-backed reports to Intelligent Agent through the connected workflow. Intelligent Engine independently evaluates the evidence and owns governance/readiness decisions.",
            "Host and Intelligent Agent infrastructure issues are diagnosed and coordinated by Intelligent Agent; the connected AI Agent performs authorized host operations through MCP; Intelligent Engine independently audits the resulting evidence. Do not assign host-only work to a Domain Engineer.",
            "Do not add product features or perform ordinary product development during Follow AGENTS.md readiness-only verification. Only readiness repairs explicitly required to make the existing project/system verifiable are permitted.",
            "At each pause or yield, print the Task Final Report table in the connected AI Agent conversation; do not create a report file."
        ],
        "retry_policy": {
            "unbounded_identical_retries": False,
            "required_before_retry": "New diagnosis and a meaningful corrective change or a documented environmental change",
            "completion_condition": "All mandatory applicable checks have fresh evidence-backed PASS; justified NOT_APPLICABLE is accepted only where the readiness gate permits it.",
            "hard_blocker_behavior": "Report the exact blocker and unperformed checks, preserve Not Ready, and resume when the missing capability becomes available."
        },
        "boundary": "Intelligent Agent owns diagnosis coordination, Engineer assignment, progress and repair/retest orchestration. Intelligent Engine independently monitors and validates evidence, permissions, governance and readiness decisions. The connected IDE AI Agent performs authorized host operations. MCP Server remains a connection/capability gateway and passive evidence store only."
    }


def _fast_execution_contract() -> dict[str, Any]:
    """Return the execution policy consumed by the connected IDE AI Agent."""
    return {
        "profile": "ALL_25_ASSESS_CANONICAL_ORDER",
        "execution_owner": "Connected IDE AI Agent",
        "reporting_owner": "Intelligent Agent",
        "report_transport": "Structured Engineer and QA reports are submitted through MCP evidence tools; MCP stores raw evidence only.",
        "coordination_owner": "Intelligent Agent",
        "mcp_role": "Connection and authorized host-capability gateway only",
        "engineer_selection": (
            "Dispatch all 25 Engineers together as one independent parallel assessment cohort through the connected IDE client's verified subagent capability. "
            "Collect all distinct role-specific results, then record them in canonical order. If parallel subagent dispatch is unavailable, report BLOCKED; do not silently serialize the cohort. "
            "Select only first-23 domain Engineers with an IMPLEMENT decision for implementation; assessment by all 25 does not require unrelated Engineers to modify files."
        ),
        "execution_rules": [
            "Inspect the relevant project areas once; avoid repeated whole-project scans.",
            "Decompose the task into small deliverables with explicit owners, acceptance criteria, and file scopes.",
            "Build a dependency graph before execution.",
            "Run independent Engineer work in parallel when file ownership, dependencies, and host capacity allow.",
            "Serialize only tasks that depend on earlier results or modify overlapping/conflicting files.",
            "Dispatch all 25 Engineers exactly once together as one parallel cohort using verified independent subagents; each returns an evidence-backed IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED decision with role-specific findings. Collect all responses before recording them in canonical order. If parallel dispatch is unavailable, stop at BLOCKED; never silently serialize.",
            "Create the MCP task with start_task and no implementation owners. Collect and record every one of the 25 Engineer assessments in canonical order. Only after 25/25, call assign_implementation_engineers with relevant first-23 Domain Engineers. Missing, generic, duplicated, or unsupported reports are not activation PASS.",
            "After all 25 valid assessments, assign implementation only to first-23 Domain Engineers with an explicit IMPLEMENT decision; NO_ACTION_REQUIRED roles never receive implementation assignments.",
            "Batch independent MCP tool calls and independent read-only checks instead of waiting between each call.",
            "Do not poll or request status after every small action; collect evidence at meaningful checkpoints.",
            "Reuse compatible installed tools and existing host tools and Intelligent Agent/Tool Manager resources; install a tool only when the actual task requires it.",
            "Let each selected Domain Engineer perform its basic self-test after its implementation batch.",
            "Require all 25 Engineers to submit structured, role-specific, evidence-backed assessment reports through MCP for Intelligent Agent coordination; Intelligent Engine independently audits every report. Implementing Engineers additionally submit self-test evidence. No Engineer reports to another Engineer or QA role.",
            "After all selected Engineer self-tests pass, run QA Automation Engineer and QA Testing Engineer independently in parallel where their test activities do not conflict.",
            "If QA finds defects, route only the evidenced defects to their responsible Domain Engineers; do not restart unrelated Engineers.",
            "After fixes and Engineer self-tests, rerun both QA tracks for the affected acceptance criteria; expand regression scope only when risk or shared changes justify it.",
            "Diagnose each failure before retrying. Do not repeat an unchanged failed action; report hard blockers with evidence.",
            "Submit every Engineer and QA report through MCP evidence tools for Intelligent Agent coordination; Intelligent Engine independently evaluates the evidence and owns governance/readiness decisions.",
            "Render the required Task Final Report directly in the connected AI Agent conversation whenever work pauses, stops, or yields control; do not create a report file."
        ],
        "parallelism_constraints": [
            "Never parallelize dependent work.",
            "Never allow concurrent writes to the same file or conflicting shared resources.",
            "Respect host CPU, memory, process, and tool concurrency limits.",
            "If safe parallel execution is unavailable for implementation batches, use the shortest dependency-respecting sequence. Assessment dispatch is different: if independent parallel subagents are unavailable, report BLOCKED and never serialize the 25-role cohort."
        ],
        "efficiency_rules": [
            "Avoid redundant planning, repeated context loading, duplicate tool discovery, unnecessary approvals, and per-step MCP round trips.",
            "Keep task context scoped and reuse already collected project facts during the same task.",
            "Verify at deliverable/checkpoint boundaries rather than after every trivial operation.",
            "Do not skip required tests or evidence to make execution appear faster."
        ],
        "completion_gate": (
            "Implementation is not complete until selected Engineer self-tests and both required final-QA "
            "tracks have evidence-backed PASS, or a justified NOT_APPLICABLE accepted by the QA gate."
        ),
        "execution_claim": (
            "This contract defines the required execution behavior. Its presence is not proof that Engineers "
            "were dispatched or work was executed; the connected IDE AI Agent must perform the operations "
            "and provide actual evidence."
        ),
    }


def prepare_workflow(prompt: str) -> dict[str, Any]:
    """Route Follow AGENTS.md to readiness-only verification and recovery policy."""
    clean_prompt = prompt.strip()
    if not clean_prompt:
        raise ValueError("Prompt must not be empty.")

    maintenance = run_due_cleanup()
    normalized = clean_prompt.casefold()
    readiness_triggers = (
        "follow agents.md",
        "follow agent.md",
        "follow agent roadmap",
        "follow agent autonomy",
    )
    if any(trigger in normalized for trigger in readiness_triggers):
        readiness = evaluate_readiness_from_file()
        ready = readiness["development_ready"]
        return {
            "system": "Intelligent Agent",
            "component": "Intelligent Engine",
            "mode": "READINESS_ONLY",
            "status": readiness["status"],
            "development_ready": ready,
            "readiness": readiness,
            "recovery_contract": _readiness_recovery_contract(),
            "execution_directive": build_readiness_execution_directive(readiness),
            "lifecycle_maintenance": maintenance,
            "next_step": (
                "All mandatory readiness gates have evidence-backed PASS. Development may begin."
                if ready
                else "Execute the readiness verification and recovery contract: diagnose each fixable failure, assign it to the responsible Engineer, repair, rebuild, and retest. Do not begin product development until the Engine confirms every mandatory gate."
            ),
        }

    plan = create_plan(clean_prompt)
    return {
        "system": "Intelligent Agent",
        "component": "Intelligent Engine",
        "mode": "DEVELOPMENT",
        "status": "EXECUTION_CONTRACT_READY",
        "plan": plan,
        "execution_contract": _fast_execution_contract(),
        "lifecycle_maintenance": maintenance,
        "next_step": (
            "The connected IDE AI Agent must consume this contract, activate all 25 Engineers for independent domain assessments, then assign implementation only to relevant Engineers; "
            "dispatch independent implementation work in parallel, respect dependencies/conflicting file ownership, "
            "complete Engineer self-tests, then run both final-QA tracks and report evidence. "
            "This preparation response does not claim that execution has started or completed."
        ),
    }


def evaluate_task_workflow(task_id: str) -> dict[str, Any]:
    """Read MCP's raw task evidence and let Intelligent Engine decide the next stage."""

    if not task_id or not task_id.strip():
        raise ValueError("task_id must not be empty.")
    session_path = MCP_SERVER_ROOT / "Runtime" / "session.json"
    try:
        session = json.loads(session_path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return {"status": "EVIDENCE_UNAVAILABLE", "task_id": task_id,
                "next_owner": "Connected AI Agent", "reason": "MCP task evidence store could not be read."}
    task = (session.get("tasks") or {}).get(task_id)
    if not isinstance(task, dict):
        return {"status": "TASK_NOT_FOUND", "task_id": task_id}
    decision = build_next_action(task)


    engineering_gate = evaluate_engineering_gate(task)
    qa_gate = evaluate_qa_gate(task)
    qa_status = "PASS" if qa_gate["status"] == "PASS" else "FAIL" if qa_gate["status"] == "REPAIR_REQUIRED" else "BLOCKED"
    evidence = []
    for report in (task.get("engineer_reports") or {}).values():
        evidence.append({"source": report.get("engineer"), "status": report.get("status"), "evidence": report.get("evidence", []), "self_test": report.get("self_test", {})})
    evidence.extend({"source": "Connected AI Agent", **item} for item in task.get("host_operations", []))
    qa_results = {"QA Automation Engineer": task.get("qa", {}).get("automation"), "QA Testing Engineer": task.get("qa", {}).get("manual")}
    final_report = build_final_report(
        {**task, "prompt": task.get("user_prompt", task.get("prompt", "")),
         "engineering_summary": evidence, "suggestions": task.get("suggestions", [])},
        {"status": "PASS" if engineering_gate["status"] == "PASS" else "INCOMPLETE", "gate": engineering_gate},
        {"status": qa_status, "results": qa_results, "gate": qa_gate}, evidence)
    decision["final_report"] = final_report["markdown"]
    decision["final_report_status"] = final_report["status"]
    decision["task_id"] = task_id
    decision["evidence_source"] = "MCP Server raw task evidence; decisions owned by Intelligent Engine"
    return decision



def build_readiness_execution_directive(readiness: dict[str, Any] | None = None) -> dict[str, Any]:
    """Build the mandatory client-consumable sequence for Follow AGENTS.md."""

    current = readiness or evaluate_readiness_from_file()
    missing_roles = current.get("engineers", {}).get("missing_or_failed", ENGINEER_NAMES)
    runtime = current.get("runtime_checks", {}).get("missing_or_failed", list(REQUIRED_RUNTIME_CHECKS))
    return {
        "trigger": "Follow AGENTS.md",
        "mode": "READINESS_ONLY",
        "automatic_execution_required": True,
        "execution_owner": "Connected VS Code AI Agent through live MCP tools",
        "coordination_owner": "Intelligent Agent",
        "mcp_server_role": "Connection, authorized capabilities, and passive evidence storage only",
        "protected_files": ["AGENTS.md"],
        "must_not": [
            "Do not ask the user to run a second prompt or manually approve routine project-scoped actions.",
            "Do not edit, move, rename, or delete AGENTS.md.",
            "Do not start product feature development.",
            "Do not claim a role, check, build, launch, or test passed without executing it and recording evidence.",
            "Do not create a Task Final Report file."
        ],
        "sequence": [
            {"step": 1, "owner": "Connected VS Code AI Agent", "action": "Call verify_agent_connection using the actual connected client identity; then call system_status, get_system_capabilities, and list_engineers. Require successful live MCP tool responses; a client-name string alone is not proof."},
            {"step": 2, "owner": "Connected VS Code AI Agent", "action": "Call run_readiness_audit and inspect the real project root and Intelligent Agent structure. Read AGENTS.md without modifying it."},
            {"step": 3, "owner": "Intelligent Agent", "action": "Prepare one 25-role cohort with Intelligent Agent/Runtime/Orchestrator.py and dispatch all 25 independent readiness subagents together through the connected IDE client's verified parallel-subagent capability. Fetch each role's get_engineer_instructions and collect distinct role-specific responses. After all responses return, record readiness evidence in canonical order with record_engineer_readiness. During recovery, retry missing/failed roles together as a retry cohort. If parallel subagent dispatch is unavailable, record BLOCKED; never silently run one-by-one. Intelligent Engine independently audits the role-specific evidence. Never fabricate PASS records."},
            {"step": 4, "owner": "Connected VS Code AI Agent", "action": "Execute each required runtime check using real MCP/host operations and record it with record_runtime_check. Diagnose and repair failed checks before retry."},
            {"step": 5, "owner": "Intelligent Engine", "action": "Re-evaluate persisted evidence using --readiness-status. Return exact remaining checks/repair owner and continue the loop; do not stop after the first audit or failure."},
            {"step": 6, "owner": "Connected VS Code AI Agent", "action": "When verification finishes or reaches a genuine blocker, run a fresh readiness evaluation and render the report table in this conversation. Include one row for each of the 25 Engineers with activation status, domain state, implementation status, readiness, test status, blockers and evidence; then list runtime/QA checks, PASS/NOT_APPLICABLE/FAIL/BLOCKED/NOT_VERIFIED results, repairs and retest outcomes, remaining blockers and the overall READY/NOT READY decision. Never omit unavailable items or claim unverified work."}
        ],
        "engineer_order": ENGINEER_NAMES,
        "roles_to_process_now": [role for role in ENGINEER_NAMES if role in missing_roles],
        "runtime_checks_to_process_now": [name for name in REQUIRED_RUNTIME_CHECKS if name in runtime],
        "runtime_check_definitions": {
            "intelligent_engine_startup": "Run the real Intelligent Engine CLI entry point and capture exit code and output.",
            "live_agent_task_round_trip": "Create a bounded verification task through start_task, record actual agent activity, read it back with get_workflow_status, and confirm persistence.",
            "tool_discovery_and_invocation": "Call discover_tools and invoke an actually available relevant tool; record the exact result.",
            "all_25_engineer_assessments": "Dispatch all 25 independent Engineer readiness subagents together as one parallel cohort. Collect distinct reports, then record them in canonical order. Each report must include unique execution_id, exact role, activation proof, role-specific actions/checks/evidence, domain_state, implementation_status (PRESENT/NOT_PRESENT/PARTIAL), domain_readiness (READY/READY_WITH_CONDITIONS/NOT_READY), domain_test_status (PASS/NOT_APPLICABLE/FAIL/BLOCKED/NOT_TESTED), and a reason plus discovery_evidence whenever a test is NOT_APPLICABLE. If verified parallel subagent dispatch is unavailable, report BLOCKED instead of serial fallback. A missing product component does not mean the Engineer failed activation.",
            "qa_automation": "QA Automation Engineer discovers available test suites/targets. If one exists, run it and capture command, working_directory, exit_code, passed count, failed count and output; fix applicable failures and rerun. If no applicable suite exists, record NOT_APPLICABLE with not_applicable=true, reason and concrete discovery_evidence. Activation/reporting still remains mandatory.",
            "qa_testing": "QA Testing Engineer discovers actual runnable application targets. If one exists, build if needed, launch it and perform real GUI/workflow interactions; capture artifact_path, attempted, result, PID and interaction evidence. If no runnable application/EXE exists, record NOT_APPLICABLE with not_applicable=true, reason and concrete discovery_evidence. Activation/reporting still remains mandatory.",
            "task_state_persistence": "Write verification task evidence, retrieve it in a fresh status read, and compare persisted values.",
            "host_permission_enforcement": "Inspect permission_status and verify an allowed project-scoped action succeeds while a disallowed/out-of-scope action is rejected without bypassing controls.",
            "project_root_cleanliness_and_path_containment": "Inspect root changes and verify workspace path restrictions; keep all Intelligent Agent artifacts under Intelligent Agent/.",
            "desktop_application_launch_and_gui_smoke_test": "If a relevant desktop app/EXE exists, build if needed, launch it, and perform a real GUI smoke test. Use NOT_APPLICABLE only when no applicable desktop app exists, with concrete evidence."
        },
        "repair_loop": {
            "fixable_failure": "Intelligent Agent diagnoses and assigns product-domain defects to the responsible Domain Engineer; it coordinates host/infrastructure repairs through the connected AI Agent. Intelligent Engine independently audits evidence. Repair, self-test, and rerun.",
            "qa_failure": "Intelligent Agent assigns the evidenced defect to its responsible Domain Engineer; Intelligent Engine audits the assignment and evidence; after repair and Engineer self-test, rerun both affected QA tracks.",
            "external_blocker": "Record the exact missing permission, credential, hardware, or external dependency; keep Development Ready false and continue independent checks."
        },
        "completion_gate": "Development Ready only when the fresh live MCP handshake, local audit, all 25 ordered role-specific Engineer readiness reports, and every mandatory applicable runtime check have fresh evidence-backed PASS. QA Automation, QA Testing or GUI checks may be NOT_APPLICABLE only with concrete discovery evidence proving no applicable test suite or runnable application exists. Any existing target must actually be run; failures must be diagnosed, repaired and rerun. Product development remains paused during this initial verification.",
        "current_readiness": current,
        "execution_claim": "This is an executable handoff contract, not evidence that the connected AI Agent has already performed the sequence."
    }


def evaluate_readiness_workflow() -> dict[str, Any]:
    """Evaluate the latest evidence and return the next automatic readiness actions."""
    readiness = evaluate_readiness_from_file()
    directive = build_readiness_execution_directive(readiness)
    ready = bool(readiness.get("development_ready"))
    return {
        "status": "READY_FOR_DEVELOPMENT" if ready else "VERIFICATION_INCOMPLETE",
        "development_ready": ready,
        "readiness": readiness,
        "next_engineer_roles": directive["roles_to_process_now"],
        "next_runtime_checks": directive["runtime_checks_to_process_now"],
        "next_action": ("All mandatory readiness evidence is fresh and PASS. Development may begin."
            if ready else "Continue the Follow AGENTS.md sequence automatically. Complete missing Engineer assessments and runtime checks, repair fixable failures, then evaluate again. Do not ask the user for another prompt."),
        "execution_directive": directive,
    }

# --- CLI entry point (Engine.py) ---
"""Intelligent Engine CLI entry point for readiness and evidence evaluation."""
import argparse
import json



def main() -> int:
    parser = argparse.ArgumentParser(description="Intelligent Engine readiness and task workflow")
    parser.add_argument("prompt", nargs="?", help="Development task or Follow AGENTS.md readiness request")
    parser.add_argument("--task-status", dest="task_id", help="Evaluate stored MCP evidence for an existing task")
    parser.add_argument("--readiness-status", action="store_true", help="Evaluate readiness evidence and return the next automatic checks")
    args = parser.parse_args()

    if args.readiness_status:
        result = evaluate_readiness_workflow()
    elif args.task_id:
        result = evaluate_task_workflow(args.task_id)
    elif args.prompt:
        result = prepare_workflow(args.prompt)
    else:
        parser.error("Provide a prompt or --task-status TASK_ID.")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
