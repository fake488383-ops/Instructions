"""Consolidated Intelligent Brain runtime."""
from __future__ import annotations
import argparse, json, os, re, tempfile, unittest
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4
from RecoveryController import run_recovery_preflight, verify_session_capabilities
from CognitiveArchitecture import CognitiveArchitecture
from MetaIntelligenceDomain import MetaIntelligenceDomain
from AutonomousExecutionController import AutonomousExecutionController
from ApprovalManager import ApprovalManager
from AutonomousRecoveryController import AutonomousRecoveryController

# --- Intelligent Brain internal: configuration ---
"""Central configuration for Intelligent Brain."""
from pathlib import Path
import os

BRAIN_ROOT = Path(__file__).resolve().parent.parent
SYSTEM_ROOT = BRAIN_ROOT.parent
REPOSITORY_ROOT = SYSTEM_ROOT.parent
ENGINEER_TEAM_ROOT = SYSTEM_ROOT / "Engineer Team"
MCP_SERVER_ROOT = SYSTEM_ROOT / "MCP Server"
REPORTS_ROOT = BRAIN_ROOT / "runtime" / "reports"
TASKS_ROOT = BRAIN_ROOT / "runtime" / "tasks"

# The host AI agent remains responsible for workspace execution.
AI_AGENT_NAME = os.getenv("INTELLIGENT_AI_AGENT", "OpenCode")
# Operational data retention: one fixed 30-day limit.
RETENTION_DAYS = 30
CLEANUP_INTERVAL_HOURS = 24
RUNTIME_ROOT = BRAIN_ROOT / "runtime"
TEMP_ROOT = RUNTIME_ROOT / "temp"
LOGS_ROOT = RUNTIME_ROOT / "logs"
ARTIFACTS_ROOT = RUNTIME_ROOT / "artifacts"
# REPORTS_ROOT and TASKS_ROOT above are also subject to the 30-day policy.

# --- Intelligent Brain internal: task state ---
"""Small persistent task identity/state primitives."""

from datetime import datetime, timezone
from uuid import uuid4
from typing import Any


VERIFIED_LESSONS_PATH = BRAIN_ROOT / "Knowledge" / "VerifiedLessons.json"


def load_verified_lessons(path: str | Path = VERIFIED_LESSONS_PATH) -> list[dict[str, Any]]:
    """Load only persisted, evidence-backed lessons; callers must revalidate before reuse."""
    target = Path(path)
    try:
        payload = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return []
    lessons = payload.get("lessons", []) if isinstance(payload, dict) else []
    return [item for item in lessons if isinstance(item, dict)] if isinstance(lessons, list) else []


def record_verified_lesson(
    lesson: str,
    *,
    scope: str,
    evidence: list[str],
    focused_tests: str,
    regression_tests: str,
    independent_qa: str,
    brain_audit: str,
    path: str | Path = VERIFIED_LESSONS_PATH,
) -> dict[str, Any]:
    """Persist a reusable lesson only after every independent verification gate passes."""
    required_text = (lesson, scope, focused_tests, regression_tests, independent_qa, brain_audit)
    if not all(isinstance(value, str) and value.strip() for value in required_text):
        raise ValueError("Lesson, scope and all verification evidence fields are required.")
    if not isinstance(evidence, list) or not evidence or not all(isinstance(item, str) and item.strip() for item in evidence):
        raise ValueError("A verified lesson requires non-empty inspectable evidence.")
    outcomes = {
        "focused_tests": focused_tests.strip().upper(),
        "regression_tests": regression_tests.strip().upper(),
        "independent_qa": independent_qa.strip().upper(),
        "brain_audit": brain_audit.strip().upper(),
    }
    failed = [name for name, result in outcomes.items() if result != "PASS"]
    if failed:
        raise PermissionError("A lesson cannot be stored until all verification gates PASS: " + ", ".join(failed))
    target = Path(path)
    existing = load_verified_lessons(target)
    record = {
        "lesson_id": f"LESSON-{uuid4().hex[:12].upper()}",
        "lesson": lesson.strip(),
        "scope": scope.strip(),
        "evidence": [item.strip() for item in evidence],
        "verification": outcomes,
        "verified_at": datetime.now(timezone.utc).isoformat(),
        "reuse_policy": "REVALIDATE_AGAINST_CURRENT_PROJECT_BEFORE_USE",
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = {"schema_version": 1, "lessons": existing + [record]}
    temporary = target.with_name(target.name + "." + uuid4().hex + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(target)
    return record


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

# --- Intelligent Brain internal: architecture policy ---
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

# --- Intelligent Brain internal: execution evidence ---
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
"""Intelligent Brain-owned task evidence evaluation and reporting decisions.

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
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE", "NOT_APPLICABLE"}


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
    # Enforce explicit, exclusive ownership of the reporting Engineer's own domain.
    scope = report.get("domain_scope")
    if not isinstance(scope, dict):
        errors.append("Report requires a domain_scope declaration.")
    else:
        if scope.get("assigned_domain") != engineer:
            errors.append("domain_scope.assigned_domain must exactly match the reporting Engineer.")
        in_scope = scope.get("in_scope_deliverables")
        if not isinstance(in_scope, list) or not in_scope or not all(str(x).strip() for x in in_scope):
            errors.append("domain_scope.in_scope_deliverables must be a non-empty list.")
        out_scope = scope.get("out_of_scope_domains")
        if not isinstance(out_scope, list):
            errors.append("domain_scope.out_of_scope_domains must be an explicit list.")
        cross_changes = scope.get("cross_domain_changes")
        if not isinstance(cross_changes, list):
            errors.append("domain_scope.cross_domain_changes must be an explicit list.")
        elif cross_changes:
            errors.append("Cross-domain implementation is prohibited; route it to the owning Engineer.")
        if scope.get("scope_violation") is not False:
            errors.append("domain_scope.scope_violation must explicitly be false.")
    status = str(report.get("status", "")).upper()
    if status not in VALID_STATUSES:
        errors.append("Report status is invalid.")
    if status in {"NO_CHANGE", "NOT_APPLICABLE"}:
        if not str(report.get("rationale", "")).strip():
            errors.append(f"{status} requires a written domain-applicability rationale.")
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


def evaluate_activation_gate(task: dict[str, Any]) -> dict[str, Any]:
    """Require all 25 role-specific activation acknowledgements for final completion."""
    required = list(DOMAIN_ENGINEERS + QA_ROLES)
    activities = task.get("activities", [])
    latest_by_role = {}
    for item in activities:
        if isinstance(item, dict) and item.get("stage") == "activation" and item.get("actor") in required:
            latest_by_role[item.get("actor")] = item
    responses = {
        role for role, item in latest_by_role.items()
        if str(item.get("status", "")).upper() == "PASS" and str(item.get("evidence", "")).strip()
    }
    missing = [role for role in required if role not in responses]
    failed = [
        {"engineer": role, "status": item.get("status"), "evidence": item.get("evidence")}
        for role, item in latest_by_role.items()
        if str(item.get("status", "")).upper() != "PASS" or not str(item.get("evidence", "")).strip()
    ]
    return {"status": "PASS" if not missing and not failed else "WAITING_FOR_ACTIVATION",
            "required": required, "acknowledged": [role for role in required if role in responses],
            "missing": missing, "failed_acknowledgements": failed}


def evaluate_assessment_gate(task: dict[str, Any]) -> dict[str, Any]:
    """Validate all 25 assessments; APPLICABLE Domain Engineer plans must declare explicit execution_dependencies."""
    required = list(DOMAIN_ENGINEERS + QA_ROLES)
    activities = task.get("activities", [])
    latest_by_role = {}
    for item in activities:
        if isinstance(item, dict) and item.get("stage") == "assessment" and item.get("actor") in required:
            latest_by_role[item.get("actor")] = item
    valid_by_role, failed = {}, []
    for role, item in latest_by_role.items():
        try:
            payload = json.loads(item.get("evidence", ""))
        except (TypeError, ValueError):
            payload = None
        is_qa = role in QA_ROLES
        valid = (
            str(item.get("status", "")).upper() == "PASS"
            and isinstance(payload, dict)
            and payload.get("decision") in {"APPLICABLE", "NOT_APPLICABLE"}
            and all(isinstance(payload.get(key), list) for key in
                    ("findings", "risks", "missing_requirements", "improvement_proposals"))
            and (payload.get("decision") != "NOT_APPLICABLE" or bool(str(payload.get("rationale", "")).strip()))
            and (is_qa or payload.get("decision") != "APPLICABLE"
                 or (isinstance(payload.get("technical_plan"), list) and bool(payload.get("technical_plan"))
                   and isinstance(payload.get("planned_files"), list)
                   and isinstance(payload.get("execution_dependencies"), list)))
        )
        if valid:
            valid_by_role[role] = payload
        else:
            failed.append({"engineer": role, "status": item.get("status"), "evidence": item.get("evidence")})
    missing = [role for role in required if role not in valid_by_role]
    return {"status": "PASS" if not missing and not failed else "WAITING_FOR_ASSESSMENTS",
            "required": required, "assessed": [role for role in required if role in valid_by_role],
            "missing": missing, "failed_assessments": failed}


def evaluate_execution_clearances(
    task: dict[str, Any],
    completed_deliverables: list[dict[str, Any]] | None = None,
    coordination_dependencies: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Require all 25 activation acknowledgements and assessments before implementation clearance."""
    activation_gate = evaluate_activation_gate(task)
    if activation_gate["status"] != "PASS":
        return {
            "status": "WAITING_FOR_ACTIVATION",
            "activation_gate": activation_gate,
            "clearances": [],
            "implementation_authorized": False,
            "reason": "No implementation or file claim is permitted until all 25 Engineers are activated and ready.",
        }
    assessment_gate = evaluate_assessment_gate(task)
    if assessment_gate["status"] != "PASS":
        return {
            "status": "WAITING_FOR_ASSESSMENTS",
            "assessment_gate": assessment_gate,
            "clearances": [],
            "implementation_authorized": False,
            "reason": "No implementation or file claim is permitted until all 25 Engineer assessments are collected and validated.",
        }
    required = task.get("selected_engineers", list(DOMAIN_ENGINEERS))
    latest = {}
    for item in task.get("activities", []):
        if isinstance(item, dict) and item.get("stage") == "assessment" and item.get("actor") in required:
            latest[item.get("actor")] = item

    plans: dict[str, dict[str, Any]] = {}
    waiting: list[dict[str, Any]] = []
    for role in required:
        activity = latest.get(role)
        if not activity or str(activity.get("status", "")).upper() != "PASS":
            waiting.append({"engineer": role, "state": "WAITING_FOR_ASSESSMENT"})
            continue
        try:
            payload = json.loads(activity.get("evidence", ""))
        except (TypeError, ValueError):
            payload = None
        if not isinstance(payload, dict) or payload.get("decision") not in {"APPLICABLE", "NOT_APPLICABLE"}:
            waiting.append({"engineer": role, "state": "WAITING_FOR_PLAN", "reason": "Assessment evidence is invalid."})
            continue
        if payload.get("decision") == "NOT_APPLICABLE":
            waiting.append({"engineer": role, "state": "NOT_APPLICABLE"})
            continue
        plan = payload.get("technical_plan")
        dependencies = payload.get("execution_dependencies")
        if (not isinstance(plan, list) or not plan or not isinstance(dependencies, list)
                or not isinstance(payload.get("planned_files"), list)
                or not all(isinstance(item, str) and item.strip() for item in payload.get("planned_files", []))):
            waiting.append({"engineer": role, "state": "WAITING_FOR_PLAN", "reason": "A non-empty technical_plan, planned_files list and explicit execution_dependencies list are required."})
            continue
        malformed = [
            dep for dep in dependencies
            if not isinstance(dep, dict)
            or not str(dep.get("engineer", "")).strip()
            or not str(dep.get("deliverable", "")).strip()
            or str(dep.get("required_state", "COMPLETED")).upper() not in {"COMPLETED", "APPROVED"}
        ]
        if malformed:
            waiting.append({"engineer": role, "state": "BLOCKED", "reason": "One or more execution_dependencies are malformed."})
            continue
        plans[role] = payload

    dependencies_by_role = {
        role: list(payload["execution_dependencies"])
        for role, payload in plans.items()
    }
    inferred_edges = coordination_dependencies if coordination_dependencies is not None else task.get("coordination_dependencies", [])
    invalid_inferred_roles: set[str] = set()
    if not isinstance(inferred_edges, list):
        invalid_inferred_roles.update(dependencies_by_role)
        inferred_edges = []
    for edge in inferred_edges:
        if not isinstance(edge, dict):
            continue
        dependent = edge.get("engineer")
        if dependent not in dependencies_by_role:
            continue
        prerequisite = edge.get("prerequisite_engineer")
        deliverable = edge.get("deliverable")
        reason, evidence = edge.get("reason"), edge.get("evidence")
        if (isinstance(prerequisite, str) and prerequisite.strip()
                and isinstance(deliverable, str) and deliverable.strip()
                and isinstance(reason, str) and reason.strip()
                and isinstance(evidence, str) and evidence.strip()
                and str(edge.get("required_state", "COMPLETED")).upper() in {"COMPLETED", "APPROVED"}):
            dependencies_by_role[dependent].append({
                "engineer": prerequisite, "deliverable": deliverable,
                "required_state": str(edge.get("required_state", "COMPLETED")).upper(),
                "coordination_reason": reason, "coordination_evidence": evidence,
            })
        else:
            invalid_inferred_roles.add(dependent)

    graph = {
        role: {str(dep["engineer"]) for dep in dependencies_by_role[role]
               if dep["engineer"] in plans}
        for role in plans
    }
    visiting: set[str] = set()
    visited: set[str] = set()
    cyclic: set[str] = set()

    def visit(node: str, trail: list[str]) -> None:
        if node in visiting:
            if node in trail:
                cyclic.update(trail[trail.index(node):])
            return
        if node in visited:
            return
        visiting.add(node)
        trail.append(node)
        for prerequisite in graph.get(node, set()):
            visit(prerequisite, trail)
        trail.pop()
        visiting.remove(node)
        visited.add(node)

    for role in graph:
        visit(role, [])

    completed = {}
    for item in completed_deliverables if completed_deliverables is not None else task.get("completed_deliverables", []):
        if not isinstance(item, dict):
            continue
        owner, deliverable = item.get("engineer"), item.get("deliverable")
        state, evidence = str(item.get("status", "")).upper(), item.get("evidence")
        if owner and deliverable and evidence:
            completed[(owner, deliverable)] = state

    clearances = []
    for role, payload in plans.items():
        if role in invalid_inferred_roles:
            clearances.append({"engineer": role, "state": "BLOCKED", "decision": "BLOCKED",
                               "approved_files": [], "execution_dependencies": dependencies_by_role[role],
                               "reason": "An inferred dependency edge is missing its prerequisite, reason or evidence."})
            continue
        if role in cyclic:
            clearances.append({"engineer": role, "state": "BLOCKED", "decision": "BLOCKED", "approved_files": [], "execution_dependencies": dependencies_by_role[role], "reason": "Circular Engineer dependency detected."})
            continue
        unmet = []
        for dep in dependencies_by_role[role]:
            owner, deliverable = dep["engineer"], dep["deliverable"]
            required_state = str(dep.get("required_state", "COMPLETED")).upper()
            actual = completed.get((owner, deliverable))
            accepted = {"COMPLETED", "APPROVED"} if required_state == "COMPLETED" else {"APPROVED"}
            if actual not in accepted:
                unmet.append({"engineer": owner, "deliverable": deliverable, "required_state": required_state, "actual_state": actual or "NOT_RECORDED"})
        if unmet:
            clearances.append({"engineer": role, "state": "WAITING_FOR_DEPENDENCIES", "decision": "WAITING_FOR_DEPENDENCIES", "approved_files": [], "execution_dependencies": dependencies_by_role[role], "unmet_dependencies": unmet})
        else:
            clearances.append({
                "engineer": role,
                "state": "READY_TO_START",
                "decision": "READY_TO_START",
                "execution_dependencies": dependencies_by_role[role],
                "approved_files": payload.get("planned_files", []),
            })

    clearances.extend(waiting)
    ready = [item["engineer"] for item in clearances if item.get("state") == "READY_TO_START"]
    pending = [item for item in clearances if item.get("state") not in {"READY_TO_START", "NOT_APPLICABLE"}]
    return {
        "status": "READY" if not pending and not cyclic else "COORDINATION_PENDING",
        "clearances": clearances,
        "ready_to_start": ready,
        "blocked_or_waiting": pending,
        "coordination_owner": "Intelligent Agent",
        "technical_plan_owner": "Each APPLICABLE Domain Engineer",
        "coordination_dependencies_owner": "Intelligent Agent; inferred edges require reason and evidence",
        "global_coordination_status_does_not_block_ready_deliverables": True,
    }


def evaluate_engineering_gate(task: dict[str, Any]) -> dict[str, Any]:
    """Final domain-report gate; each Engineer's own assessment is enforced at its execution boundary."""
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
        elif str(report.get("status", "")).upper() in {"PASS", "NO_CHANGE", "NOT_APPLICABLE"}:
            accepted.append(role)
        else:
            unresolved.append({"engineer": role, "status": report.get("status"),
                               "evidence": report.get("evidence", [])})
    passed = not missing and not unresolved
    return {
        "status": "PASS" if passed else "WAITING_FOR_ENGINEERS" if missing else "REPAIR_REQUIRED",
        "passed": passed, "selected": selected, "accepted": accepted,
        "missing_reports": missing, "unresolved_reports": unresolved,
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
    """Return the next Brain decision; enforce the global 25/25 assessment gate before implementation."""
    host_operations = task.get("host_operations", [])
    failed_host = [item for item in host_operations if str(item.get("status", "")).upper() in {"FAIL", "BLOCKED"}]
    if failed_host:
        latest = failed_host[-1]
        status = "HOST_REPAIR_REQUIRED" if str(latest.get("status")).upper() == "FAIL" else "HOST_BLOCKED"
        return {"status": status, "host_operation": latest, "next_owner": "Connected AI Agent",
                "coordinator": "Intelligent Brain",
                "next_action": "Intelligent Brain diagnoses the host-level failure and directs the connected AI Agent to perform an authorized corrective host operation; do not route it to a Domain Engineer unless it is proven to be a product-domain defect."}
    activation = evaluate_activation_gate(task)
    if activation["status"] != "PASS":
        return {"status": "WAITING_FOR_ACTIVATION", "activation_gate": activation,
                "next_owner": "Intelligent Agent",
                "next_action": "Collect all 25 role-specific activation acknowledgements before any development implementation."}
    assessments = evaluate_assessment_gate(task)
    if assessments["status"] != "PASS":
        return {"status": "WAITING_FOR_ASSESSMENTS", "assessment_gate": assessments,
                "next_owner": "Intelligent Agent",
                "next_action": "Collect and validate all 25 independent assessments (25/25). No Domain Engineer may claim files or begin implementation until this global gate passes."}
    engineering = evaluate_engineering_gate(task)
    if engineering["status"] != "PASS":
        return {"status": engineering["status"], "engineering_gate": engineering,
                "next_owner": "Intelligent Agent",
                "next_action": "The 25/25 gate has passed. Continue applicable Domain Engineer work only after its valid plan and dependency-based READY_TO_START clearance; collect remaining reports and route evidenced repairs."}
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


def classify_issue(owner: str | None, failure_area: str | None = None) -> dict[str, str]:
    """Route product defects to their Domain Engineer and system-operation defects to Brain."""
    operational_areas = {
        "mcp", "connection", "handshake", "tool_discovery", "engineer_discovery",
        "engineer_activation", "activation", "brain_runtime", "dispatcher",
        "workflow", "evidence_schema", "evidence_validation", "readiness_gate",
        "runtime_state", "session_state", "reporting", "tool_manager_coordination",
        "intelligent_agent_framework", "internal_test", "internal_configuration",
    }
    if owner in DOMAIN_ENGINEERS:
        return {"owner_type": "DOMAIN_ENGINEER", "owner": owner,
                "repair_owner": owner, "execution_actor": "Connected IDE AI Agent",
                "rule": "The owning Domain Engineer repairs and self-tests only its project-domain deliverable; QA independently retests."}
    if str(failure_area or "").strip().lower() in operational_areas or owner in {
        None, "", "Intelligent Brain", "Intelligent Agent", "MCP Server",
        "Connected AI Agent", "Tool Manager"
    }:
        return {"owner_type": "INTELLIGENT_AGENT_OPERATIONAL",
                "owner": "Intelligent Brain", "repair_owner": "Intelligent Brain",
                "execution_actor": "Connected IDE AI Agent",
                "rule": "Intelligent Brain owns diagnosis, repair decisions, orchestration and re-audit; the connected IDE AI Agent executes authorized host operations; MCP remains a passive gateway."}
    return {"owner_type": "UNCLASSIFIED_BLOCKED", "owner": "Intelligent Brain",
            "repair_owner": "Intelligent Brain",
            "execution_actor": "Connected IDE AI Agent",
            "rule": "Do not guess an Engineer. Brain must establish root cause and exact ownership before repair."}

# --- Intelligent Brain internal: decision policy ---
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

# --- Intelligent Brain internal: project analysis ---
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
"""Evidence-gated learning and controlled self-improvement for Intelligent Brain.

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


def record_learning_manager_lesson(task_id: str, issue_signature: str, lesson: str,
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


# --- Intelligent Brain internal: lifecycle ---
"""Safe 30-day cleanup for Intelligent Agent-managed runtime data.

This module deliberately refuses paths outside the configured runtime root and
never follows symlinks. Tool uninstall decisions are handled separately by
Intelligent Brain after checking tool ownership, dependencies, active tasks,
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
    if not _is_within(runtime_root, BRAIN_ROOT):
        result.errors.append("Configured runtime root is outside Intelligent Brain.")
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
    """Run cleanup at Intelligent Brain startup/workflow entry when the 24-hour interval is due.

    This is an in-process due check, not an OS background scheduler. It runs when
    Intelligent Brain is invoked; it cannot run while the host/Intelligent Brain is stopped.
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
        "execution_scope": "Intelligent Brain startup/workflow entry only; no background run while Intelligent Brain is stopped.",
    }

# --- Task intake and analysis ---
"""Record the Brain-owned task analysis brief; technical planning belongs to Engineers."""
from typing import Any



def analyze_task(prompt: str) -> dict[str, Any]:
    clean_prompt = prompt.strip()
    if not clean_prompt:
        raise ValueError("Prompt must not be empty.")

    task = create_task(clean_prompt)
    return {
        "task": task,
        "analysis_status": "READY_FOR_ENGINEER_ASSESSMENT",
        "brain_analysis": {
            "user_goal": clean_prompt,
            "scope": "Understand and preserve the user's stated goal, constraints and expected outcome.",
            "boundary": (
                "Intelligent Brain analyzes and clarifies the task brief only. It does not select "
                "eligible domains, decompose technical deliverables, design solutions or create "
                "implementation plans on behalf of Engineers."
            ),
        },
        "engineer_directive": (
            "Broadcast the same task brief and relevant project context to all 25 Engineers. "
            "Each Engineer independently determines APPLICABLE or NOT_APPLICABLE for its own "
            "domain. Every APPLICABLE Domain Engineer creates its own non-empty domain-specific "
            "technical plan and explicit execution_dependencies. No implementation begins until all 25 independent assessments are collected and validated (25/25 global start gate). "
            "After that gate, each applicable deliverable still requires Intelligent Agent READY_TO_START clearance. QA Engineers assess QA scope but do not "
            "create product implementation plans. NOT_APPLICABLE Engineers provide a reason "
            "and perform no implementation."
        ),
        "required_coordination": [
            "Activate all 25 Engineers with the same analyzed task brief",
            "Collect each Engineer's independent domain assessment and validate its own decision",
            "Do not begin implementation until the global 25/25 assessment gate passes",
            "Require every APPLICABLE Engineer to declare execution_dependencies; coordinate all plans and issue per-deliverable READY_TO_START clearance only after prerequisites are verified",
            "Collect and revalidate all 25 assessments before final QA/completion",
            "Build and maintain the dependency graph; validate architecture/interface/resource prerequisites, conflicts and cycles; issue per-deliverable execution clearance without authoring or replacing Engineer plans",
        ],
        "note": (
            "This function records the task analysis and Engineer handoff contract. "
            "It does not generate technical solutions or Engineer implementation plans."
        ),
    }

# --- Qa_manager.py ---
"""Validate selected Engineer self-tests and the two independent final-QA outcomes."""

QA_ROLES = ("QA Automation Engineer", "QA Testing Engineer")


def engineer_self_test_gate(engineer_results):
    """Gate final QA after all 23 Domain Engineers have submitted their domain reports."""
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
        elif status in {"NO_CHANGE", "NOT_APPLICABLE"} and isinstance(item.get("rationale"), str) and item["rationale"].strip():
            pass
        else:
            failures.append(f"{role}: self-test status is {status}")

        normalized.append({"engineer": role, "status": status, "self_test": self_test or {}})

    return {
        "status": "PASS" if not failures else "BLOCKED",
        "ready_for_final_qa": not failures,
        "results": normalized,
        "failures": failures,
        "reason": "All 23 Domain Engineers passed self-verification or recorded justified NOT_APPLICABLE."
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
    """Convert QA findings into evidence-backed repair recommendations for Intelligent Agent; Intelligent Brain does not dispatch Engineers."""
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
        "decision_owner": "Intelligent Brain",
        "qa_retest_roles_after_repairs": list(QA_ROLES) if assignments and not unresolved else [],
        "rule": "QA Engineers submit findings to Intelligent Agent. Intelligent Brain independently validates finding evidence and ownership; Intelligent Agent dispatches the fix to the responsible Domain Engineer.",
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
        "decision_owner": "Intelligent Brain",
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
            "rule": "Final QA is gated until all 23 Domain Engineers provide passing self-tests or justified NOT_APPLICABLE reports.",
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
        "rule": "Both dedicated QA roles must provide independent evidence-backed PASS or justified NOT_APPLICABLE outcomes. QA failures are routed to Intelligent Brain for Domain Engineer assignment and QA retesting.",
    }

# --- Readiness_manager.py ---
"""Evidence-based initial readiness evaluation owned by Intelligent Brain."""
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
    "intelligent_brain_startup",
    "live_agent_verification_round_trip",
    "tool_discovery_and_invocation",
    "engineer_profile_discovery_and_routing",
    "brain_plan_generation_no_execution",
    "framework_failure_diagnosis_and_repair",
    "tool_manager_installation_and_cleanup",
    "qa_automation",
    "qa_testing",
    "verification_state_persistence",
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
    """Validate one complete, role-specific parallel readiness inspection report."""
    if not isinstance(item, dict) or item.get("status") != "PASS":
        return False
    try:
        evidence = json.loads(str(item.get("evidence", "")))
    except (TypeError, ValueError):
        return False
    if (not isinstance(evidence, dict) or evidence.get("role") != role
            or evidence.get("result") != "PASS" or evidence.get("activation_status") != "ACTIVATED"
            or evidence.get("mode") != "READINESS_ONLY"
            or evidence.get("development_work_performed") is not False):
        return False
    if not str(evidence.get("execution_id", "")).strip():
        return False
    inspection = evidence.get("inspection")
    findings = evidence.get("findings")
    if (not isinstance(inspection, dict)
            or inspection.get("domain") != role
            or not isinstance(inspection.get("inspected_paths"), list) or not inspection.get("inspected_paths")
            or not isinstance(inspection.get("existing_assets"), list)
            or not isinstance(inspection.get("missing_items"), list)
            or not isinstance(findings, list) or not findings
            or not all(isinstance(x, str) and x.strip() for x in findings)):
        return False
    actions, checks = evidence.get("actions"), evidence.get("checks")
    required_checks = {"profile_read", "activation", "domain_inspection", "findings_reported", "no_project_changes"}
    valid_checks = (isinstance(checks, list) and bool(checks)
        and all(isinstance(x, dict) and str(x.get("name", "")).strip()
                and x.get("result") == "PASS" and str(x.get("evidence", "")).strip() for x in checks))
    return (
        isinstance(actions, list) and bool(actions) and all(isinstance(x, str) and x.strip() for x in actions)
        and valid_checks and required_checks.issubset({x.get("name") for x in checks if isinstance(x, dict)})
    )


def evaluate_readiness(session: dict[str, Any]) -> dict[str, Any]:
    """Evaluate fresh live connection, all Engineer activations and verification-only evidence."""
    audit = session.get("local_audit")
    connection = session.get("agent_connection")
    runtime_checks = session.get("runtime_checks") or {}
    engineer_checks = session.get("engineer_checks") or {}
    try:
        handshake_at = datetime.fromisoformat(connection["verified_at"])
        if handshake_at.tzinfo is None:
            handshake_at = handshake_at.replace(tzinfo=timezone.utc)
    except (KeyError, TypeError, ValueError):
        handshake_at = None

    activated_roles, missing_roles = [], []
    for role in ENGINEER_NAMES:
        item = engineer_checks.get(role)
        valid = (handshake_at is not None and _valid_engineer_activation(role, item)
                 and _recorded_at_or_after(item, "recorded_at", handshake_at))
        (activated_roles if valid else missing_roles).append(role)

    passed_runtime, missing_runtime = [], []
    for name in REQUIRED_RUNTIME_CHECKS:
        item = runtime_checks.get(name)
        status = item.get("status") if isinstance(item, dict) else None
        evidence = str(item.get("evidence", "")).strip() if isinstance(item, dict) else ""
        accepted_status = status == "PASS" or (status == "NOT_APPLICABLE" and name in {"qa_testing", "desktop_application_launch_and_gui_smoke_test"})
        valid = (handshake_at is not None and accepted_status and bool(evidence)
                 and _recorded_at_or_after(item, "recorded_at", handshake_at))
        details = {}
        if valid:
            try: details = json.loads(evidence)
            except (TypeError, ValueError): details = {}
        if name == "brain_plan_generation_no_execution" and valid:
            plan = details.get("verification_plan") if isinstance(details, dict) else None
            valid = (isinstance(details, dict) and details.get("mode") == "READINESS_ONLY"
                and details.get("verification_plan_generated") is True
                and details.get("development_task_created") is False
                and details.get("product_source_files_modified") == []
                and isinstance(plan, dict)
                and isinstance(plan.get("checks"), list) and bool(plan["checks"])
                and isinstance(plan.get("owners"), list) and bool(plan["owners"])
                and isinstance(plan.get("evidence_requirements"), list) and bool(plan["evidence_requirements"])
                and isinstance(plan.get("repair_retest_order"), list) and bool(plan["repair_retest_order"]))
        if name == "framework_failure_diagnosis_and_repair" and valid:
            valid = (isinstance(details, dict) and details.get("fault_injected") is True
                and details.get("failure_detected") is True and details.get("root_cause_identified") is True
                and details.get("repair_applied") is True and details.get("retest_passed") is True
                and str(details.get("repair_scope", "")).startswith("Intelligent Agent/")
                and details.get("product_source_files_modified") == []
                and bool(details.get("diagnosis_evidence")) and bool(details.get("repair_evidence"))
                and bool(details.get("retest_evidence")))
        if name == "tool_manager_installation_and_cleanup" and valid:
            installs = details.get("installation_results") if isinstance(details, dict) else None
            valid = (isinstance(details, dict) and details.get("discovery_completed") is True
                and isinstance(details.get("required_tools"), list)
                and isinstance(installs, list)
                and all(isinstance(x, dict) and x.get("status") == "PASS"
                    and str(x.get("tool", "")).strip() and str(x.get("version", "")).strip()
                    for x in installs)
                and isinstance(details.get("tool_verification_results"), list)
                and {x.get("tool") for x in details["tool_verification_results"] if isinstance(x, dict)} == set(details["required_tools"])
                and all(isinstance(x, dict) and x.get("status") == "PASS"
                    and str(x.get("version", "")).strip() and str(x.get("invocation_evidence", "")).strip()
                    for x in details["tool_verification_results"])
                and details.get("cleanup_audit_completed") is True
                and details.get("cleanup_safety_review_completed") is True
                and isinstance(details.get("cleanup_candidates"), list))
        if name == "qa_automation" and valid:
            commands = details.get("commands") if isinstance(details, dict) else None
            inventory = details.get("project_inventory") if isinstance(details, dict) else None
            valid = (isinstance(commands, list) and bool(commands) and all(
                isinstance(c, dict) and str(c.get("command", "")).strip()
                and str(c.get("working_directory", "")).strip() and c.get("exit_code") == 0
                and isinstance(c.get("passed"), int) and c.get("passed") > 0 and c.get("failed") == 0
                and isinstance(c.get("errors"), int) and c.get("errors") == 0
                for c in commands)
                and isinstance(inventory, dict) and inventory.get("inspected") is True
                and isinstance(inventory.get("project_empty"), bool)
                and bool(inventory.get("evidence")))
        if name == "qa_testing" and valid:
            if not isinstance(details, dict):
                valid = False
            elif details.get("not_applicable") is True:
                valid = (
                    bool(details.get("discovery_evidence"))
                    and details.get("runnable_targets_found") == 0
                    and details.get("prebuilt_artifacts") == []
                    and isinstance(details.get("build_definitions_inventory"), list)
                    and details.get("build_commands_executed") == []
                )
            else:
                artifacts = details.get("prebuilt_artifacts")
                launches = details.get("launch_results")
                valid = (
                    bool(details.get("discovery_evidence"))
                    and isinstance(details.get("runnable_targets_found"), int)
                    and details["runnable_targets_found"] > 0
                    and isinstance(artifacts, list)
                    and len(artifacts) == details["runnable_targets_found"]
                    and all(isinstance(x, str) and x.strip() for x in artifacts)
                    and isinstance(details.get("build_definitions_inventory"), list)
                    and details.get("build_commands_executed") == []
                    and isinstance(launches, list)
                    and len(launches) == len(artifacts)
                    and all(
                        isinstance(x, dict) and x.get("attempted") is True
                        and x.get("result") == "PASS" and str(x.get("artifact_path", "")).strip()
                        and isinstance(x.get("pid"), int) and x.get("pid") > 0
                        and isinstance(x.get("interactions"), list) and bool(x.get("interactions"))
                        and all(isinstance(item, dict) and str(item.get("action", "")).strip()
                            and item.get("result") == "PASS" and str(item.get("evidence", "")).strip()
                            for item in x["interactions"])
                        for x in launches
                    )
                )
        if name == "desktop_application_launch_and_gui_smoke_test" and status == "PASS" and valid:
            launch = details.get("launch") if isinstance(details, dict) else None
            interactions = details.get("interactions") if isinstance(details, dict) else None
            valid = (isinstance(launch, dict) and launch.get("attempted") is True
                and launch.get("result") == "PASS" and bool(launch.get("artifact_path"))
                and isinstance(launch.get("pid"), int) and launch.get("pid") > 0
                and isinstance(interactions, list) and bool(interactions)
                and all(isinstance(x, dict) and str(x.get("action", "")).strip()
                    and x.get("result") == "PASS" and str(x.get("evidence", "")).strip() for x in interactions))
        if name == "desktop_application_launch_and_gui_smoke_test" and status == "NOT_APPLICABLE":
            try: details = json.loads(evidence)
            except (TypeError, ValueError): details = {}
            valid = (isinstance(details, dict) and details.get("not_applicable") is True
                and bool(details.get("discovery_evidence")) and details.get("launchable_application_found") is False
                and handshake_at is not None and _recorded_at_or_after(item, "recorded_at", handshake_at))
        elif name not in {"brain_plan_generation_no_execution", "tool_manager_installation_and_cleanup",
                          "qa_automation", "qa_testing", "desktop_application_launch_and_gui_smoke_test"} and valid:
            valid = (isinstance(details, dict) and str(details.get("action", "")).strip()
                and details.get("result") == "PASS" and str(details.get("evidence", "")).strip())
        (passed_runtime if valid else missing_runtime).append(name)

    audit_pass = (handshake_at is not None and isinstance(audit, dict) and audit.get("status") == "PASS"
        and _recorded_at_or_after(audit, "checked_at", handshake_at))
    connection_pass = (isinstance(connection, dict) and connection.get("status") == "PASS"
        and bool(str(connection.get("client_name", "")).strip()) and handshake_at is not None)
    profiles_required = len(ENGINEER_NAMES)
    profiles_present = audit.get("engineer_profiles_present", 0) if isinstance(audit, dict) else 0
    profiles_pass = audit_pass and profiles_present == profiles_required
    activations_pass = len(activated_roles) == profiles_required and not missing_roles
    ready = audit_pass and connection_pass and profiles_pass and activations_pass and not missing_runtime
    return {
        "status": "READY_FOR_DEVELOPMENT" if ready else "VERIFICATION_INCOMPLETE",
        "development_ready": ready,
        "local_audit_status": audit.get("status", "NOT_RUN") if isinstance(audit, dict) else "NOT_RUN",
        "ide_agent_mcp_connection": "PASS" if connection_pass else "NOT_VERIFIED",
        "engineer_profiles": {
            "required": profiles_required, "present": profiles_present,
            "activated_and_responded": len(activated_roles), "activated_roles": activated_roles,
            "missing_or_failed": missing_roles,
            "activation_policy": "Initial Follow AGENTS.md readiness broadcasts activation to all 25 Engineers simultaneously. Each independently records ACTIVATED, read-only domain inspection and findings; no READY/NOT_READY or APPLICABLE/NOT_APPLICABLE readiness labels are used. Normal development separately collects all 25 task assessments and requires the validated 25/25 gate before implementation."
        },
        "runtime_checks": {"required": len(REQUIRED_RUNTIME_CHECKS), "passed": len(passed_runtime),
            "missing_or_failed": missing_runtime,
            "records": [runtime_checks[n] for n in REQUIRED_RUNTIME_CHECKS if n in runtime_checks]},
        "note": "Development Ready requires a fresh live MCP handshake, all 25 fresh role-specific Engineer activation/response records, verification-only plan evidence, and every mandatory applicable runtime check. No product development is permitted during readiness."
    }

def load_readiness_evidence(session_path: Path | None = None) -> dict[str, Any]:
    """Load the MCP gateway's raw session evidence without modifying it."""
    path = session_path or (BRAIN_ROOT / "runtime" / "state" / "mcp_evidence.json")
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
        ("Engineer Activation (25/25)", report.get("activation_gate", {})),
        ("Engineer Assessments (25/25)", report.get("assessment_gate", {})),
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
    activation = evaluate_activation_gate(task)
    assessment = evaluate_assessment_gate(task)
    qa_status = str(qa.get("status", "NOT_REPORTED")).upper()
    qa_reason = qa.get("reason")
    qa_valid = qa_status == "PASS" or (
        qa_status == "NOT_APPLICABLE" and isinstance(qa_reason, str) and bool(qa_reason.strip())
    )
    host_operations = task.get("host_operations", [])
    host_operations_valid = all(isinstance(item, dict) and str(item.get("status", "")).upper() in {"PASS", "NOT_APPLICABLE"} and (str(item.get("status", "")).upper() != "NOT_APPLICABLE" or bool(item.get("reason"))) for item in host_operations)
    acceptance = task.get("acceptance_criteria", [])
    acceptance_valid = isinstance(acceptance, list) and bool(acceptance) and all(isinstance(item, dict) and str(item.get("status", "")).upper() == "PASS" and str(item.get("evidence", "")).strip() for item in acceptance)
    governance = task.get("governance_gate", {})
    governance_valid = isinstance(governance, dict) and governance.get("status") == "PASS"
    complete = (execution_status == "PASS" and qa_valid and activation["status"] == "PASS"
                and assessment["status"] == "PASS" and host_operations_valid and acceptance_valid and governance_valid)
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
        "activation_gate": activation,
        "assessment_gate": assessment,
        "execution": execution,
        "qa": qa,
        "evidence": evidence,
        "blockers": task.get("blockers", "NONE"),
        "remaining_work": task.get("remaining_work", "NONE"),
        "next_action": task.get("next_action", "NONE"),
        "suggestions": suggestions_payload,
        "host_operations_gate": {"status": "PASS" if host_operations_valid else "BLOCKED", "operations": host_operations},
        "acceptance_criteria_gate": {"status": "PASS" if acceptance_valid else "BLOCKED", "criteria": acceptance},
        "governance_gate": governance,
        "completion_rule": "Completion requires all 25 activation acknowledgements and valid assessments, all applicable Domain Engineer reports and self-tests, both QA gates, all host operations PASS or evidenced NOT_APPLICABLE, all acceptance criteria PASS with evidence, and Intelligent Brain governance PASS. No implementation may begin until all 25 independent Engineer assessments are collected and validated (25/25 global start gate); after that gate, each APPLICABLE Domain Engineer still requires its own valid technical plan and dependency-based READY_TO_START clearance.",
    }
    report["markdown"] = render_final_report_markdown(report)
    return report

# --- Intelligent Brain internal: tool governance ---
"""Intelligent Brain-side policy and usage metadata for managed tools.

Tool Manager is a passive shared folder/reference. This module does not install,
update, or uninstall software; an Engineer or Intelligent Brain performs
authorized host operations and records evidence here.
"""
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

TOOL_MANAGER_ROOT = "Intelligent Agent/Tool Manager"
BRAIN_ROOT = Path(__file__).resolve().parent.parent
TOOL_USAGE_PATH = BRAIN_ROOT / "runtime" / "tool_usage.json"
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
        "owner": "Intelligent Brain / requesting Engineer",
        "tool_manager_role": "passive shared folder and reference only",
        "managed_root": TOOL_MANAGER_ROOT,
        "policy": [
            "Check existing host and shared installations before installing",
            "Reuse compatible tools and avoid duplicate installations",
            "An Engineer may install a missing tool genuinely required for its domain task within permissions",
            "Intelligent Agent coordinates tool discovery and task-scoped installation; the responsible Engineer performs authorized installation, while Intelligent Brain verifies policy compliance and evidence",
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
    """Intelligent Brain decision packet for 30-day-unused tools; actual uninstall is host-executed."""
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
        "decision_owner": "Intelligent Brain",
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
        raise PermissionError("A current Intelligent Brain-approved removal plan for this exact tool is required.")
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
"""Top-level workflow entry point and fast-execution policy for Intelligent Brain."""
from typing import Any




import json


def _readiness_recovery_contract() -> dict[str, Any]:
    """Define recovery for initial readiness without starting product development."""
    return {
        "recovery_owner": "Intelligent Agent",
        "verification_authority": "Intelligent Brain",
        "execution_owner": "Connected IDE AI Agent through authorized MCP host capabilities",
        "qa_reporting_owner": "QA Automation and QA Testing Engineers report findings to Intelligent Agent; Intelligent Brain audits evidence",
        "policy": [
            "Keep the entire Follow AGENTS.md run in READINESS_ONLY mode. Never create or execute a product development task.",
            "Generate and execute a verification checklist only: connection, runtime, Engineer activations, tools, persistence, permissions, QA and reporting.",
            "Capture exact command, working directory, target, exit code, output, artifact path and reproducible steps for every failure.",
            "For Intelligent Agent framework, Brain-test, MCP connection/test, activation, dispatcher, evidence-schema or verification failures, QA records exact evidence and Intelligent Brain owns and drives the operational repair. Do not assign these internal failures to an unrelated Domain Engineer.",
            "For a proven project/application defect, the exact owning Domain Engineer repairs only its domain and self-tests. For an Intelligent Agent operational defect, Intelligent Brain owns diagnosis, repair decisions and re-audit; the connected IDE AI Agent executes authorized host operations through MCP. MCP remains a passive gateway.",
            "If an existing product build/application fails, activate the responsible Domain Engineer in DIAGNOSTIC_ONLY mode to inspect and report root cause and proposed fix; do not modify product/application source code during READINESS_ONLY.",
            "QA Engineers never implement product repairs. They submit evidence and findings to Intelligent Agent, then rerun the affected tests after the owning Engineer's repair.",
            "After every permitted framework repair, rerun the exact failed check and relevant regressions, persist before/after evidence, and obtain a fresh Intelligent Brain audit; do not repeat an unchanged failing action.",
            "Keep project source, AGENTS.md and unrelated files unchanged. Only framework/runtime/verification infrastructure and its tests/configuration may be repaired.",
            "If the project is empty or has no runnable target, QA Testing records discovery evidence and NOT_APPLICABLE rather than inventing a build.",
            "If the project is empty, report three next-step choices: provide existing project files, separately authorize a new development task, or leave the project empty. Do not choose or start one automatically.",
            "Use unbounded evidence-driven recovery for recoverable failures, with a new diagnosis/strategy per attempt, timeouts, backoff, resource limits, durable checkpoints and no-progress detection. Pause only for a proven hard blocker or unsafe action.",
            "Never claim READY while any required check is failed, blocked, missing, stale or unsupported by evidence.",
            "After all verification gates pass, stop and wait for a separate user-authorized development task."
        ],
        "retry_policy": {
            "mode": "UNBOUNDED_EVIDENCE_DRIVEN_RECOVERY",
            "fixed_retry_limit": None,
            "unbounded_identical_retries": False,
            "required_before_retry": "Persist new diagnosis evidence and select a materially different repair/test strategy; never replay an unchanged failed action.",
            "required_cycle": ["detect_failure", "capture_logs_and_exact_output", "classify_root_cause_and_owner", "plan_repair", "execute_authorized_repair", "owner_self_test", "targeted_retest", "relevant_regression_tests", "independent_QA_retest", "persist_fresh_evidence", "fresh_Brain_reaudit"],
            "continuation_rule": "The connected IDE AI Agent must keep invoking the next Brain action and executing it without returning control to the user while the Brain state is recoverable and non-terminal.",
            "terminal_states": ["COMPLETE", "HARD_BLOCKED"],
            "completion_condition": "All mandatory applicable readiness checks have fresh evidence-backed PASS; only genuinely inapplicable application checks may be NOT_APPLICABLE with discovery evidence.",
            "hard_blocker_behavior": "Report exact blocker and unperformed checks, preserve NOT READY, and resume when the missing capability becomes available."
        },
        "boundary": "Intelligent Brain owns readiness diagnosis, recovery, evidence, permissions and readiness decisions. Connected IDE AI Agent performs authorized host operations. MCP Server remains a connection/capability gateway and passive evidence store."
    }



def _fast_execution_contract() -> dict[str, Any]:
    """Return the execution policy consumed by the connected IDE AI Agent."""
    return {
        "profile": "FULL_TEAM_INDEPENDENT_PARALLEL",
        "execution_owner": "Connected IDE AI Agent",
        "reporting_owner": "Intelligent Agent",
        "report_transport": "Structured Engineer and QA reports are submitted through MCP evidence tools; MCP stores raw evidence only.",
        "coordination_owner": "Intelligent Agent",
        "mcp_role": "Connection and authorized host-capability gateway only",
        "engineer_selection": (
            "Activate all 25 roles together with the same task brief and collect every independent APPLICABLE/NOT_APPLICABLE assessment. No implementation begins until the 25/25 assessment gate passes. Each APPLICABLE Domain Engineer then creates/owns its technical plan plus explicit execution_dependencies. Intelligent Agent coordinates plans and issues per-deliverable clearance; only READY_TO_START work may begin. QA Engineers assess scope before the global gate and perform final independent QA after domain reports. "
            "Do not preselect relevant domains or prescribe Engineer solutions."
        ),
        "execution_rules": [
            "Inspect the relevant project areas once; avoid repeated whole-project scans.",
            "Broadcast the task brief and acceptance criteria without preselecting domain contributors or dictating their technical deliverables.",
            "Require each APPLICABLE Engineer to declare an explicit `execution_dependencies` list in its plan (empty only when genuinely independent). Intelligent Agent builds the dependency graph before implementation, checks architecture decisions, interfaces, shared resources and cycles, then issues per-deliverable `READY_TO_START` execution clearance.",
            "Invoke evaluate_execution_clearances after plans arrive and whenever prerequisite evidence changes; issue only the returned READY_TO_START clearances and record them through MCP coordination evidence before file claims or self-test evidence.",
            "All 25 roles activate and assess independently before any implementation. No Domain Engineer may claim files, create implementation files or modify project code until all 25 valid assessments have been collected and validated (25/25 global start gate).",
            "After the 25/25 gate, an APPLICABLE Domain Engineer may implement only with its own valid technical plan, explicit execution_dependencies and Intelligent Agent READY_TO_START clearance.",
            "QA Engineers acknowledge activation and assess QA scope early, but begin independent final QA only after all applicable Domain Engineer reports and self-tests are complete.",
            "Run only READY_TO_START independent deliverables in parallel; dependent deliverables wait for their named prerequisites to reach the required completed/approved state.",
            "Serialize dependent tasks and overlapping/conflicting files/resources; pause only the affected deliverable when a new dependency appears.",
            "Activate all 25 roles with concise task context; share the same task and project context with every role.",
            "Before acting, every Domain Engineer must declare its exact role-owned domain, in-scope deliverables, out-of-scope domains, an empty cross_domain_changes list, and scope_violation=false.",
            "Engineers have exclusive domain ownership: Architecture Engineer owns architecture; Performance Engineer owns profiling, benchmarking, bottleneck diagnosis and performance optimization; every other specialist discipline belongs to its correspondingly named Engineer.",
            "No Engineer may perform another Engineer's specialist analysis, design, implementation, optimization, approval or repair. Local implementation choices and self-tests are allowed only as part of the Engineer's own deliverable.",
            "Route every out-of-domain finding with evidence to Intelligent Agent. Since all 23 Domain Engineers are already activated, Intelligent Agent reactivates the responsible owner only when a concrete follow-up or repair is required. Follow Architecture Engineer's approved architecture.",
            "Every Domain Engineer report must include domain_scope with assigned_domain, non-empty in_scope_deliverables, out_of_scope_domains, empty cross_domain_changes, and scope_violation=false. Reject missing declarations or cross-domain changes.",
            "Batch independent MCP tool calls and independent read-only checks instead of waiting between each call.",
            "Do not poll or request status after every small action; collect evidence at meaningful checkpoints.",
            "Reuse compatible installed tools and shared Tool Manager resources; install a tool only when the actual task requires it.",
            "Let each selected Domain Engineer perform its basic self-test after its implementation batch.",
            "Require each selected Engineer to submit a structured evidence-backed report to Intelligent Brain through MCP; no Engineer reports to another Engineer or QA role.",
            "After all selected Engineer self-tests pass, run QA Automation Engineer and QA Testing Engineer independently in parallel where their test activities do not conflict.",
            "If QA finds defects, route only the evidenced defects to their responsible Domain Engineers; do not restart unrelated Engineers.",
            "After fixes and Engineer self-tests, rerun both QA tracks for the affected acceptance criteria; expand regression scope only when risk or shared changes justify it.",
            "Diagnose each failure before retrying. Do not repeat an unchanged failed action; report hard blockers with evidence.",
            "Submit every Engineer and QA report to Intelligent Brain through MCP evidence tools; the Intelligent Brain evaluates all reports and owns the final outcome.",
            "Render the required Task Final Report directly in the connected AI Agent conversation whenever work pauses, stops, or yields control; do not create a report file."
        ],
        "parallelism_constraints": [
            "Never parallelize dependent work; do not start a dependent deliverable until its declared prerequisite evidence is completed/approved.",
            "Never allow concurrent writes to the same file or conflicting shared resources.",
            "Respect host CPU, memory, process, and tool concurrency limits.",
            "If safe parallel execution is unavailable, use the shortest dependency-respecting sequence."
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
            "component": "Intelligent Brain",
            "mode": "READINESS_ONLY",
            "status": readiness["status"],
            "development_ready": ready,
            "readiness": readiness,
            "recovery_contract": _readiness_recovery_contract(),
            "verified_lessons_for_revalidation": load_verified_lessons(),
            "execution_directive": build_readiness_execution_directive(readiness),
            "dispatch": dispatch_next_readiness_action(readiness),
            "lifecycle_maintenance": maintenance,
            "next_step": (
                "All mandatory readiness gates have evidence-backed PASS. Development may begin."
                if ready
                else "Do not stop at discovery. Run --readiness-plan, then repeatedly run --readiness-next, execute its single returned MCP/host action, persist actual evidence, and re-evaluate with --readiness-status. For failures, complete diagnosis, owning-Engineer repair, self-test, QA retest and fresh Brain audit. Keep product/application source unchanged and do not create a development task."
            ),
        }

    task_analysis = analyze_task(clean_prompt)
    return {
        "system": "Intelligent Agent",
        "component": "Intelligent Brain",
        "mode": "DEVELOPMENT",
        "status": "EXECUTION_CONTRACT_READY",
        "task_analysis": task_analysis,
        "execution_contract": _fast_execution_contract(),
        "verified_lessons_for_revalidation": load_verified_lessons(),
        "lifecycle_maintenance": maintenance,
        "next_step": (
            "The connected IDE AI Agent must activate all 25 Engineers together with the same task brief and collect each independent APPLICABLE/NOT_APPLICABLE assessment. "
            "Do not begin implementation until Intelligent Brain validates all 25 assessments (25/25 global start gate). "
            "Then only APPLICABLE Domain Engineers implement under dependency-based READY_TO_START clearance, complete their self-tests, and hand off to both independent final-QA tracks. "
            "This preparation response does not claim that execution has started or completed."
        ),
    }


def evaluate_task_workflow(task_id: str) -> dict[str, Any]:
    """Read MCP's raw task evidence and let Intelligent Brain decide the next stage."""

    if not task_id or not task_id.strip():
        raise ValueError("task_id must not be empty.")
    session_path = BRAIN_ROOT / "runtime" / "state" / "mcp_evidence.json"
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
    decision["evidence_source"] = "MCP Server raw task evidence; decisions owned by Intelligent Brain"
    return decision



def build_readiness_execution_directive(readiness: dict[str, Any] | None = None) -> dict[str, Any]:
    """Build the mandatory verification-only sequence for Follow AGENTS.md."""
    current = readiness or evaluate_readiness_from_file()
    profiles = current.get("engineer_profiles", {})
    missing_roles = profiles.get("missing_or_failed", ENGINEER_NAMES)
    runtime = current.get("runtime_checks", {}).get("missing_or_failed", list(REQUIRED_RUNTIME_CHECKS))
    return {
        "trigger": "Follow AGENTS.md",
        "mode": "READINESS_ONLY",
        "automatic_execution_required": True,
        "execution_owner": "Connected VS Code AI Agent through live MCP tools",
        "coordination_owner": "Intelligent Agent",
        "verification_authority": "Intelligent Brain",
        "mcp_server_role": "Connection, authorized capabilities, and passive evidence storage only",
        "protected_files": ["AGENTS.md"],
        "must_not": [
            "Do not create or execute a product development task.",
            "Do not edit product/application source code or add product features.",
            "Do not edit, move, rename, or delete AGENTS.md.",
            "Do not claim a role, check, build, launch, or test passed without executing it and recording evidence.",
            "Do not create a Task Final Report file."
        ],
        "sequence": [
            {"step": 1, "owner": "Connected VS Code AI Agent", "action": "Call verify_agent_connection using the actual connected client; then call system_status, get_system_capabilities, list_engineers and run_readiness_audit. Read AGENTS.md without modifying it."},
            {"step": 2, "owner": "Intelligent Agent with Intelligent Brain", "action": "Invoke the real Intelligent Brain readiness entry point and capture its returned structured plan (checks, owners, dependencies, evidence requirements and repair/retest order). Persist plan-generation evidence; record mode READINESS_ONLY, verification_plan_generated=true, development_task_created=false and product_source_files_modified=[]. A function definition or proposed contract without an actual invocation/output is NOT PASS. Do not execute a development task."},
            {"step": 3, "owner": "Connected VS Code AI Agent with Intelligent Agent coordination", "action": "Broadcast activation to all 25 Engineers simultaneously in canonical roster order. Load all 25 role instructions in parallel; each Engineer independently performs a read-only inspection limited to its own domain and submits one report containing activation_status=ACTIVATED, inspection (domain, inspected_paths, existing_assets, missing_items), findings and evidence. Empty folders/domains are recorded as findings, never as APPLICABLE/NOT_APPLICABLE or READY/NOT_READY labels. Collect and validate all 25 individual reports (25/25) before continuing. No product task, implementation, product source/test/build-output changes or generated product files are allowed."},
            {"step": 4, "owner": "Connected VS Code AI Agent with Intelligent Agent coordination", "action": "Discover existing tools, identify only genuinely required missing tools from Intelligent Brain/Engineer/QA runtime needs, install only those within the managed Tool Manager scope, verify version and real invocation, then run tool_manager_cleanup_audit and review consumers/dependencies. Do not install arbitrary baseline tools."},
            {"step": 5, "owner": "QA Automation Engineer", "action": "Run actual Intelligent Brain and MCP framework test suites; record exact commands, working directories, exit codes, pass/fail/error counts and output. Persist the combined QA Automation outcome through MCP record_runtime_check(check_name=qa_automation): use FAIL whenever any suite has a non-zero exit code, failed tests or errors; use PASS only when every required suite has exit code 0, failed=0 and errors=0. Include all suite-level counts, tracebacks and output in the evidence JSON; never leave failures only in conversational prose. For each failure/error, provide root-cause evidence to Intelligent Brain. Brain first classifies root cause: project/application defect goes to the exact owning Domain Engineer; Intelligent Agent/MCP/activation/dispatcher/evidence/test-harness defect stays Brain-owned. Connected IDE AI Agent executes authorized host operations. QA reruns targeted tests plus relevant regressions and updates the same runtime-check record with each attempt. Never weaken assertions or claim a stale-test mismatch without proof and passing retest."},
            {"step": 6, "owner": "QA Testing Engineer", "action": "Inspect the project read-only and inventory every existing EXE and prebuilt runnable application artifact. Launch each existing EXE/artifact and record exact path, launch result and process evidence; perform GUI interactions only after successful launch and only in a safe isolated context. Do not compile or run build commands because they may create project files. If no prebuilt runnable artifact exists, record that absence as an inspection finding with discovery evidence; do not assign a separate readiness/applicability status to the Engineer."},
            {"step": 7, "owner": "Intelligent Brain", "action": "Own the complete recovery loop: diagnose from captured logs/output; classify ownership first: route a proven project/application defect to its exact owning Domain Engineer; keep Intelligent Agent framework, MCP connection, activation, dispatcher, evidence/state and verification defects owned by Intelligent Brain; use the connected IDE AI Agent for authorized host operations through MCP; request QA targeted/regression retests; then obtain a fresh independent Intelligent Brain audit. During READINESS_ONLY, do not modify product/application source. For an existing product EXE/build failure, use the responsible Engineer in DIAGNOSTIC_ONLY mode and report the blocker unless the cause is confined to authorized launch harness, packaging/test configuration or environment setup. Persist each stage's evidence and continue without a fixed retry limit. After each unsuccessful attempt, revise the diagnosis or repair strategy, run self-test/QA retests, re-audit and immediately request the next action; pause only for a proven hard blocker or unsafe action."},
            {"step": 8, "owner": "Intelligent Brain", "action": "Re-evaluate persisted evidence using --readiness-status. Continue remaining verification and repair/retest actions until every mandatory applicable gate passes or a genuine external blocker remains."},
            {"step": 9, "owner": "Connected VS Code AI Agent", "action": "Run one final fresh readiness evaluation and render a truthful verification report in this conversation. Development remains paused until the user separately starts a development task."}
        ],
        "engineer_roster": ENGINEER_NAMES,
        "engineer_activation_roster": ENGINEER_NAMES,
        "engineer_activation_mode": "PARALLEL",
        "roles_to_process_now": missing_roles,
        "runtime_checks_to_process_now": [name for name in REQUIRED_RUNTIME_CHECKS if name in runtime],
        "runtime_check_definitions": {
            "intelligent_brain_startup": "Run the real Intelligent Brain CLI entry point and capture exit code and output.",
            "live_agent_verification_round_trip": "Use a verification-only record/round-trip; do not create a product development task.",
            "tool_discovery_and_invocation": "Call discover_tools and invoke a relevant available tool; capture exact output.",
            "engineer_profile_discovery_and_routing": "Verify all 25 profiles are present and readable; activate all 25 simultaneously and collect 25 separate reports containing ACTIVATED/ACTIVATION_FAILED, read-only domain inventory, existing assets, missing items, findings and proof that no product project files changed.",
            "brain_plan_generation_no_execution": "Invoke the real Intelligent Brain readiness entry point; capture and persist its structured plan with checks, owners, dependencies, evidence requirements and repair/retest order; prove no development task was created and no product source file changed. A declared function or unexecuted contract is not evidence.",
            "framework_failure_diagnosis_and_repair": "Use a disposable fault in Intelligent Agent test/runtime fixtures and persist the full loop: failure detection, root-cause classification, Brain-owned operational repair (host-executed by connected IDE AI Agent), owner self-test, QA retest, fresh Intelligent Brain audit and fixture cleanup; never edit product source.",
            "tool_manager_installation_and_cleanup": "Verify only genuinely required missing tools are installed and invoked; run cleanup audit and consumer/dependency safety review.",
            "qa_automation": "Run actual Intelligent Agent framework automated test suites and separately inventory product test assets read-only. If the product project has no tests/testable assets, record the absence as a finding with inspected paths and evidence while still running available Intelligent Agent framework tests. Do not create tests or modify product files during readiness.",
            "qa_testing": "Read-only inventory all existing prebuilt EXE/application artifacts and build definitions. Launch every prebuilt artifact and capture a separate launch result, PID and real GUI interactions for each. Record build_commands_executed=[]; never compile or generate artifacts during READINESS_ONLY. If no prebuilt runnable artifact exists, report an empty artifact inventory and the discovery evidence as findings; do not assign a separate readiness/applicability status to the QA Testing Engineer.",
            "verification_state_persistence": "Persist and reload verification evidence without creating a development task.",
            "host_permission_enforcement": "Verify allowed/denied workspace boundaries through actual MCP operations.",
            "project_root_cleanliness_and_path_containment": "Confirm AGENTS.md unchanged, no product source changes, and no generated Intelligent Agent files outside its folder.",
            "desktop_application_launch_and_gui_smoke_test": "Launch only an existing prebuilt application artifact and perform real GUI interactions in a safe isolated context; do not build or generate project artifacts. If none exists, provide discovery-backed NOT_APPLICABLE."
        },
        "execution_claim": "This is an executable verification handoff, not evidence that checks have already passed. Product development is explicitly prohibited during this sequence."
    }

READINESS_AUTONOMOUS_CONTROLLER = {
    "mode": "CONTINUE_UNTIL_TERMINAL",
    "fixed_retry_limit": None,
    "decision_owner": "Intelligent Brain",
    "execution_owner": "Connected IDE AI Agent through authorized MCP capabilities",
    "continue_after": ["ACTION_REQUIRED", "RECOVERY_REQUIRED", "FAIL", "ERROR", "recoverable BLOCKED"],
    "terminal_states": ["COMPLETE", "HARD_BLOCKED"],
    "next_action_command": "python \"Intelligent Agent/Intelligent Brain/Runtime/Brain.py\" --readiness-next",
    "pause_only_for": [
        "verified missing user/administrator authority",
        "unavailable credential, permission, host capability, hardware or external service",
        "unsafe/destructive action requiring intervention"
    ],
    "retry_rule": "No fixed retry count; every failed attempt requires fresh evidence and a materially revised diagnosis or repair strategy."
}


def _readiness_recovery_history(session: dict[str, Any], check_name: str) -> dict[str, Any]:
    """Summarize persisted attempts and flag repeated identical outcomes for strategy revision."""
    history_map = session.get("runtime_check_history", {})
    items = history_map.get(check_name, []) if isinstance(history_map, dict) else []
    items = [item for item in items if isinstance(item, dict)] if isinstance(items, list) else []
    recent = items[-3:]
    signatures = {(str(item.get("status", "")).upper(), str(item.get("evidence", ""))) for item in recent}
    attempts_map = session.get("runtime_check_attempts", {})
    total_attempts = attempts_map.get(check_name, 0) if isinstance(attempts_map, dict) else 0
    if not isinstance(total_attempts, int) or total_attempts < len(items):
        total_attempts = len(items)
    return {
        "total_attempts": total_attempts,
        "retained_attempts": len(items),
        "recent_attempts": recent,
        "no_progress_detected": len(recent) >= 3 and len(signatures) == 1,
        "required_response": (
            "Do not repeat the same command or repair. Re-open the root-cause diagnosis, inspect new evidence and choose a materially different strategy."
            if len(recent) >= 3 and len(signatures) == 1 else
            "Compare this attempt with prior evidence and select the next evidence-backed action."
        ),
    }


def _verified_readiness_hard_blocker(record: Any) -> dict[str, Any] | None:
    """Accept a terminal blocker only when the host supplies structured intervention evidence."""
    if not isinstance(record, dict) or str(record.get("status", "")).upper() != "BLOCKED":
        return None
    try:
        details = json.loads(str(record.get("evidence", "")))
    except (TypeError, ValueError):
        return None
    if not isinstance(details, dict) or details.get("hard_blocker") is not True:
        return None
    required = ("blocker_type", "evidence", "intervention_required", "resume_condition")
    if not all(isinstance(details.get(key), str) and details[key].strip() for key in required):
        return None
    allowed = {"AUTHORITY", "CREDENTIAL", "PERMISSION", "HOST_CAPABILITY", "HARDWARE", "EXTERNAL_SERVICE", "SAFETY"}
    if str(details.get("blocker_type", "")).upper() not in allowed:
        return None
    return details


def _readiness_record_requires_recovery(check_name: str, record: Any) -> tuple[bool, str]:
    """Treat failed, blocked, stale or malformed recorded evidence as a recovery trigger."""
    if not isinstance(record, dict):
        return False, ""
    status = str(record.get("status", "")).upper()
    if status in {"FAIL", "BLOCKED", "ERROR"}:
        return True, f"Persisted runtime check status is {status}."
    if status == "PASS":
        return True, "A PASS record exists but Brain rejected its freshness or evidence contract."
    if status == "NOT_APPLICABLE" and check_name not in {
        "qa_testing", "desktop_application_launch_and_gui_smoke_test"
    }:
        return True, "NOT_APPLICABLE is not permitted for this mandatory runtime check."
    return False, ""


def dispatch_next_readiness_action(readiness: dict[str, Any] | None = None,
                                    session: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return one evidence-driven next action; the connected IDE agent executes it."""
    current_session = session if session is not None else load_readiness_evidence()
    current = readiness if readiness is not None else evaluate_readiness(current_session)
    connection = current_session.get("agent_connection")
    if not isinstance(connection, dict) or not connection.get("verified_at"):
        recovery = AUTONOMOUS_RECOVERY_CONTROLLER.start_case(
            "Live MCP session connection and callable tool evidence are missing",
            "MCP_CLIENT_CONNECTION",
            evidence=["Brain readiness evidence contains no verified_at timestamp for the connected IDE session."]
        )
        return {
            "state": "RECOVERY_REQUIRED",
            "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
            "action_id": "readiness:connect",
            "owner": "Intelligent Brain",
            "operation": "BRAIN_OWNED_MCP_CONNECTION_RECOVERY",
            "recovery_case": recovery["case"],
            "recovery_next_action": recovery["next_action"],
            "initial_mcp_probe": {"tool": "verify_agent_connection", "arguments": {"client_name": AI_AGENT_NAME}},
            "rule": "Brain owns diagnosis, repair decisions, checkpoints and verification. The connected IDE AI Agent executes available authorized host actions. MCP Server remains passive. If the client reload/restart capability is not exposed, preserve this same recovery case and record the precise host-capability blocker; do not loop an unavailable operation.",
            "then": "Execute the recovery_next_action, record its actual result using --recovery-record, then call --readiness-next again. Resume this same recovery case until complete or a proven external hard blocker."
        }
    if current.get("local_audit_status") != "PASS":
        return {
            "state": "ACTION_REQUIRED",
            "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
            "action_id": "readiness:local-audit",
            "owner": "Connected IDE AI Agent", "operation": "RUN_LOCAL_READINESS_AUDIT",
            "mcp_calls": [
                {"tool": "system_status", "arguments": {}},
                {"tool": "get_system_capabilities", "arguments": {}},
                {"tool": "list_engineers", "arguments": {}},
                {"tool": "run_readiness_audit", "arguments": {}}
            ],
            "then": "Execute the action, persist actual evidence, then continue the autonomous controller using the attached next_action_command until COMPLETE or a proven HARD_BLOCKED state."
        }

    runtime_records = current_session.get("runtime_checks") or {}
    missing_runtime = current.get("runtime_checks", {}).get("missing_or_failed", [])
    plan_name = "brain_plan_generation_no_execution"
    if plan_name in missing_runtime:
        existing_plan = runtime_records.get(plan_name, {})
        verified_plan_blocker = _verified_readiness_hard_blocker(existing_plan)
        if verified_plan_blocker:
            return {
                "state": "HARD_BLOCKED",
                "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
                "action_id": "readiness:hard-blocked:" + plan_name,
                "owner": "User/Administrator or external dependency owner",
                "failed_check": plan_name,
                "blocker": verified_plan_blocker,
                "remaining_checks": missing_runtime,
                "resume_condition": verified_plan_blocker["resume_condition"],
            }
        plan_recovery, plan_recovery_reason = _readiness_record_requires_recovery(plan_name, existing_plan)
        if plan_recovery:
            recovery = AUTONOMOUS_RECOVERY_CONTROLLER.start_case(
                f"Readiness check {plan_name} failed: {plan_recovery_reason}",
                "INTELLIGENT_BRAIN_FRAMEWORK",
                evidence=[str(existing_plan.get("evidence", ""))]
            )
            return {
                "state": "RECOVERY_REQUIRED",
                "recovery_case": recovery["case"],
                "recovery_next_action": recovery["next_action"],
                "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
                "action_id": "readiness:recover:" + plan_name,
                "owner": "Intelligent Brain",
                "operation": "DIAGNOSE_REPAIR_SELF_TEST_QA_RETEST_REAUDIT",
                "failed_check": plan_name,
                "failure_evidence": existing_plan.get("evidence", "") if isinstance(existing_plan, dict) else "",
                "recovery_reason": plan_recovery_reason,
                "attempt_history": _readiness_recovery_history(current_session, plan_name),
                "required_sequence": [
                    "Capture the actual readiness-plan command output and diagnose why Brain rejected or the command failed.",
                    "Repair only the Brain/framework-owned cause through the connected IDE AI Agent; preserve AGENTS.md and product source.",
                    "Run Brain self-tests, targeted QA and relevant regression tests.",
                    "Persist the new attempt, request a fresh Brain audit and continue the autonomous controller."
                ],
                "continuation": READINESS_AUTONOMOUS_CONTROLLER,
                "product_source_changes_forbidden": True
            }
        return {
            "state": "ACTION_REQUIRED",
            "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
            "action_id": "readiness:plan",
            "owner": "Intelligent Brain",
            "operation": "GENERATE_AND_RECORD_READINESS_PLAN",
            "command": "python \"Intelligent Agent/Intelligent Brain/Runtime/Brain.py\" --readiness-plan",
            "record_tool": "record_runtime_check",
            "record_arguments": {"check_name": plan_name, "status": "PASS",
                "evidence": "<JSON containing actual command output and verification_plan>"},
            "evidence_contract": {
                "mode": "READINESS_ONLY", "verification_plan_generated": True,
                "development_task_created": False, "product_source_files_modified": [],
                "verification_plan_required_fields": ["checks", "owners", "evidence_requirements", "repair_retest_order"]
            },
            "guard": "Run the command first. Record PASS only after capturing its actual structured output.",
            "then": "After recording the plan evidence, immediately request and execute the next Brain action; do not pause for recoverable failures."
        }

    missing_roles = current.get("engineer_profiles", {}).get("missing_or_failed", [])
    if missing_roles:
        return {
            "state": "ACTION_REQUIRED",
            "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
            "action_id": "readiness:activate:all-25",
            "owner": "Intelligent Brain",
            "operation": "ACTIVATE_AND_INSPECT_ALL_25_ENGINEERS_IN_PARALLEL_READ_ONLY",
            "dispatch_mode": "PARALLEL",
            "engineer_count": len(missing_roles),
            "total_engineers_required": len(ENGINEER_NAMES),
            "engineers_to_activate": missing_roles,
            "canonical_roster": ENGINEER_NAMES,
            "inspection_contract": {
                "mode": "READINESS_ONLY",
                "dispatch_rule": "Send activation requests to every listed Engineer concurrently; do not wait for one Engineer before activating another.",
                "independent_work": "Each Engineer loads its own instructions and inspects only its own domain read-only.",
                "required_report_fields": ["engineer_name", "execution_id", "activation_status", "inspection", "findings", "actions", "checks"],
                "activation_status_values": ["ACTIVATED", "ACTIVATION_FAILED"],
                "inspection_fields": ["domain", "inspected_paths", "existing_assets", "missing_items"],
                "findings_rule": "Report what actually exists and what is missing. Empty folders, absent source code, absent tests or absent runnable targets are findings, not activation/applicability statuses.",
                "collection_gate": "Wait for all 25 separate Engineer reports, validate each report, and proceed only when the 25/25 activation-and-inspection gate is complete.",
                "product_project_changes_must_be": [],
                "allowed_system_evidence_writes": ["Intelligent Agent-owned runtime/state and report locations"]
            },
            "parallel_mcp_requests": [
                {"tool": "get_engineer_instructions", "arguments": {"engineer_name": role}}
                for role in missing_roles
            ],
            "record_each_report_with": "record_engineer_activation",
            "recording_rule": "After each independent inspection completes, persist that Engineer's own report. All 25 inspections may run concurrently; report persistence must remain individually attributable to its Engineer.",
            "guard": "Do not create a product task, implement, edit/delete product source/tests/build outputs, or generate product artifacts during readiness. Record only actual inspection findings and evidence. If activation fails, record ACTIVATION_FAILED with exact evidence.",
            "then": "After the parallel batch has completed and all individual reports are persisted, call Brain.py --readiness-status and --readiness-next; then continue the attached autonomous controller until COMPLETE or a proven HARD_BLOCKED state."
        }

    if missing_runtime:
        check_name = missing_runtime[0]
        existing = runtime_records.get(check_name, {})
        verified_blocker = _verified_readiness_hard_blocker(existing)
        if verified_blocker:
            return {
                "state": "HARD_BLOCKED",
                "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
                "action_id": "readiness:hard-blocked:" + check_name,
                "owner": "User/Administrator or external dependency owner",
                "failed_check": check_name,
                "blocker": verified_blocker,
                "remaining_checks": missing_runtime,
                "resume_condition": verified_blocker["resume_condition"],
                "rule": "Pause only on this evidence-backed external/authority/safety blocker. Preserve checkpoints and resume the autonomous controller when the stated condition is met."
            }
        recovery_required, recovery_reason = _readiness_record_requires_recovery(check_name, existing)
        if recovery_required:
            recovery = AUTONOMOUS_RECOVERY_CONTROLLER.start_case(
                f"Readiness check {check_name} failed: {recovery_reason}",
                "INTELLIGENT_BRAIN_FRAMEWORK",
                evidence=[str(existing.get("evidence", ""))]
            )
            return {
                "state": "RECOVERY_REQUIRED",
                "recovery_case": recovery["case"],
                "recovery_next_action": recovery["next_action"],
                "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
                "action_id": "readiness:recover:" + check_name,
                "owner": "Intelligent Brain", "operation": "DIAGNOSE_REPAIR_SELF_TEST_QA_RETEST_REAUDIT",
                "failed_check": check_name, "failure_evidence": existing.get("evidence", "") if isinstance(existing, dict) else "",
                "recovery_reason": recovery_reason,
                "attempt_history": _readiness_recovery_history(current_session, check_name),
                "ownership_policy": classify_issue(None, "intelligent_agent_framework"),
                "retry_policy": {
                    "fixed_retry_limit": None,
                    "no_identical_retries": True,
                    "next_attempt_requires": "Fresh diagnosis evidence and a materially changed repair or verification strategy.",
                    "continue_until": ["All mandatory checks have fresh PASS evidence", "A genuine external/authority/safety hard blocker is proven"],
                    "checkpoint_after_each_attempt": True
                },
                "required_sequence": [
                    "Capture exact failed commands, tracebacks/logs, exit codes, environment and affected files; preserve original failure evidence.",
                    "Diagnose root cause and classify ownership. Brain/runtime/MCP/dispatcher/evidence/test-harness defects remain owned by Intelligent Brain; product defects go only to their exact Domain Engineer.",
                    "Create a minimal, reversible repair plan, inspect the current diff and preserve protected files and domain boundaries.",
                    "Connected IDE AI Agent executes the authorized repair; MCP Server remains a passive connection/capability/evidence gateway.",
                    "Run the repair owner's self-tests, then targeted tests, relevant regression tests and independent QA retests.",
                    "If any check still fails, compare new evidence, revise the diagnosis/strategy and continue; do not return control to the user merely because an attempt failed.",
                    "Persist fresh attempt evidence and invoke a fresh Brain audit, then immediately request and execute the next Brain action."
                ],
                "continuation": {
                    "required": True,
                    "next_command": "python \"Intelligent Agent/Intelligent Brain/Runtime/Brain.py\" --readiness-next",
                    "do_not_pause_for": ["FAIL", "ERROR", "recoverable BLOCKED", "test regression", "repair attempt failure"],
                    "pause_only_for": ["verified missing user/administrator authority", "unavailable credential/permission/host capability/hardware/external service", "unsafe or destructive action requiring intervention"],
                    "terminal_states": ["COMPLETE", "HARD_BLOCKED"]
                },
                "product_source_changes_forbidden": True
            }

        return {
            "state": "ACTION_REQUIRED",
            "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
            "action_id": "readiness:check:" + check_name,
            "owner": "Connected IDE AI Agent with Intelligent Brain coordination",
            "operation": "EXECUTE_RUNTIME_CHECK_AND_RECORD_EVIDENCE",
            "check_name": check_name,
            "check_definition": build_readiness_execution_directive(current).get("runtime_check_definitions", {}).get(check_name, ""),
            "record_tool": "record_runtime_check",
            "record_arguments": {"check_name": check_name, "status": "PASS",
                "evidence": "<JSON evidence from the actual executed check>"},
            "guard": "Do not record PASS until the complete evidence contract is satisfied. Record FAIL with exact output otherwise.",
            "then": "After recording actual PASS/FAIL evidence, immediately request and execute the next Brain action. A FAIL or ERROR enters recovery and is not a user-facing stopping point."
        }

    if current.get("development_ready") is not True:
        return {
            "state": "RECOVERY_REQUIRED",
            "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
            "action_id": "readiness:unresolved-gate",
            "owner": "Intelligent Brain", "operation": "DIAGNOSE_UNRESOLVED_READINESS_GATE",
            "readiness_snapshot": current,
            "rule": "Do not return COMPLETE because missing-check lists are empty. Brain must identify the unresolved gate, create a recovery action, collect fresh evidence and re-audit.",
            "next": "Resolve the exact blocker or prove a genuine external hard blocker; then call Brain.py --readiness-next again."
        }
    return {
        "state": "COMPLETE",
        "autonomous_controller": READINESS_AUTONOMOUS_CONTROLLER,
        "action_id": "readiness:final-audit",
        "owner": "Intelligent Brain", "operation": "FINAL_FRESH_READINESS_AUDIT",
        "result": current.get("status", "UNKNOWN"),
        "development_ready": True,
        "next": "All mandatory readiness gates passed with fresh evidence. Render the final report; development remains paused until a separate development task is authorized."
    }


def build_readiness_plan() -> dict[str, Any]:
    """Generate the structured READINESS_ONLY plan from the current Brain policy."""
    readiness = evaluate_readiness_from_file()
    directive = build_readiness_execution_directive(readiness)
    return {
        "mode": "READINESS_ONLY", "verification_plan_generated": True,
        "development_task_created": False, "product_source_files_modified": [],
        "verification_plan": {
            "checks": [{"name": name, "description": description} for name, description in directive["runtime_check_definitions"].items()],
            "owners": ["Intelligent Brain", "Connected IDE AI Agent", "All 25 Engineers",
                       "QA Automation Engineer", "QA Testing Engineer"],
            "evidence_requirements": ["Fresh MCP handshake and local profile audit",
                "25 individually attributable parallel role activation records, each with a read-only domain inspection, findings and no-change evidence", "Actual command/tool output and exit codes",
                "Engineer self-test, QA retest and fresh Brain audit evidence"],
            "repair_retest_order": ["Capture failure evidence", "Diagnose root cause",
                "Classify root cause and assign correct owner (Domain Engineer for project defect; Intelligent Brain for internal operational defect)", "Repair within READINESS_ONLY scope",
                "Engineer self-test", "QA targeted and regression retest",
                "Persist evidence", "Fresh Intelligent Brain audit"]
        },
        "next_action": dispatch_next_readiness_action(readiness)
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
        "next_action": ("All readiness gates passed. Verification is complete; wait for a separate user development task."
            if ready else "Continue READINESS_ONLY: complete missing checks; owning Domain Engineers repair project-domain defects only; Intelligent Brain owns and drives MCP/connection/activation/dispatcher/evidence/framework recovery, with connected IDE AI Agent executing authorized host operations; require self-test, QA retest and fresh Brain audit. Never modify product/application source or start development."),
        "execution_directive": directive,
        "dispatch": dispatch_next_readiness_action(readiness),
    }

# --- Autonomous execution control integration ---
AUTONOMOUS_EXECUTION_CONTROLLER = AutonomousExecutionController(REPOSITORY_ROOT)
APPROVAL_MANAGER = ApprovalManager(RUNTIME_ROOT / "approvals" / "approval_state.json", project_root=REPOSITORY_ROOT)


def get_autonomous_execution_contract(available_mcp_tools: list[str] | None = None) -> dict[str, Any]:
    """Return the executable host-agent contract and current MCP capability requirements."""
    return AUTONOMOUS_EXECUTION_CONTROLLER.build_contract(available_mcp_tools)


def evaluate_action_approval(task_id: str, action: dict[str, Any]) -> dict[str, Any]:
    """Authorize routine scoped actions or create a durable approval request."""
    return APPROVAL_MANAGER.evaluate_or_request(task_id, action)


def resolve_action_approval(request_id: str, decision: str) -> dict[str, Any]:
    """Resolve an exceptional approval and return same-task resume instructions."""
    return APPROVAL_MANAGER.resolve(request_id, decision)


def get_standing_authorization_status() -> dict[str, Any]:
    """Return the persistent one-time standing authorization and its scopes."""
    return APPROVAL_MANAGER.get_standing_authorization()


def revoke_standing_authorization() -> dict[str, Any]:
    """Revoke the standing authorization explicitly."""
    return APPROVAL_MANAGER.revoke_standing_authorization()


def record_autonomous_action_result(action_id: str, strategy_fingerprint: str,
                                    status: str, evidence: str) -> dict[str, Any]:
    """Persist action evidence and reject unchanged repeated failed strategies."""
    return AUTONOMOUS_EXECUTION_CONTROLLER.record_action_result(
        action_id, strategy_fingerprint, status, evidence
    )


# --- Brain-owned Autonomous Recovery integration ---
AUTONOMOUS_RECOVERY_CONTROLLER = AutonomousRecoveryController(
    RUNTIME_ROOT / "recovery" / "autonomous_recovery_state.json"
)


def start_autonomous_recovery(failure: str, scope: str = "INTELLIGENT_AGENT_FRAMEWORK",
                              evidence: list[str] | None = None) -> dict[str, Any]:
    """Open a persistent recovery case; Intelligent Brain remains the sole owner."""
    return AUTONOMOUS_RECOVERY_CONTROLLER.start_case(failure, scope, evidence)


def get_autonomous_recovery_action(case_id: str, executor_available: bool = True) -> dict[str, Any]:
    """Ask Brain's recovery state machine for the next executable recovery action."""
    return AUTONOMOUS_RECOVERY_CONTROLLER.next_action(case_id, executor_available)


def record_autonomous_recovery_result(case_id: str, action: str, strategy_fingerprint: str,
                                      status: str, evidence: str,
                                      details: dict[str, Any] | None = None) -> dict[str, Any]:
    """Record real host evidence and advance or reopen the Brain-owned recovery lifecycle."""
    return AUTONOMOUS_RECOVERY_CONTROLLER.record_result(
        case_id, action, strategy_fingerprint, status, evidence, details
    )


def get_autonomous_recovery_case(case_id: str) -> dict[str, Any]:
    return AUTONOMOUS_RECOVERY_CONTROLLER.get_case(case_id)


# --- Autonomous Cognitive Architecture integration ---
COGNITIVE_ARCHITECTURE = CognitiveArchitecture()
META_INTELLIGENCE_DOMAIN = MetaIntelligenceDomain()


def get_cognitive_architecture_status() -> dict[str, Any]:
    """Return the Brain's Meta-Intelligence architecture and registered capabilities."""
    result = COGNITIVE_ARCHITECTURE.status()
    result["domain_hierarchy"] = META_INTELLIGENCE_DOMAIN.status()
    return result


def propose_brain_capability(capability_id: str, name: str, purpose: str,
                             evidence: list[str], approach: str,
                             test_plan: list[str], rollback_plan: str) -> dict[str, Any]:
    """Record a capability gap and route a controlled extension proposal."""
    return COGNITIVE_ARCHITECTURE.propose_capability(
        capability_id, name, purpose, evidence, approach, test_plan, rollback_plan
    )


def activate_brain_capability(proposal_id: str, implementation_ref: str,
                              focused_tests: dict[str, Any], regression_tests: dict[str, Any],
                              independent_qa: dict[str, Any], brain_audit: dict[str, Any],
                              rollback_ref: str) -> dict[str, Any]:
    """Activate a new capability only after all independent verification gates pass."""
    return COGNITIVE_ARCHITECTURE.activate_capability(
        proposal_id, implementation_ref, focused_tests, regression_tests,
        independent_qa, brain_audit, rollback_ref
    )


# --- Intelligent Brain internal: CLI entry point ---
"""Intelligent Brain CLI entry point for readiness and evidence evaluation."""
import argparse
import json



def main() -> int:
    parser = argparse.ArgumentParser(description="Intelligent Brain readiness and task workflow")
    parser.add_argument("prompt", nargs="?", help="Development task or Follow AGENTS.md readiness request")
    parser.add_argument("--task-status", dest="task_id", help="Evaluate stored MCP evidence for an existing task")
    parser.add_argument("--readiness-status", action="store_true", help="Evaluate persisted readiness evidence")
    parser.add_argument("--readiness-next", action="store_true", help="Return the single next evidence-driven readiness action")
    parser.add_argument("--readiness-plan", action="store_true", help="Generate the structured READINESS_ONLY verification plan")
    parser.add_argument("--recovery-preflight", action="store_true", help="Diagnose MCP client configuration and persist a recovery checkpoint")
    parser.add_argument("--recovery-session-tools", nargs="*", help="Verify MCP tool names reported by the connected IDE client")
    parser.add_argument("--recovery-start", nargs=2, metavar=("FAILURE", "SCOPE"), help="Open a persistent Brain-owned autonomous recovery case")
    parser.add_argument("--recovery-case-next", metavar="CASE_ID", help="Get the next Brain-directed recovery action")
    parser.add_argument("--recovery-case-status", metavar="CASE_ID", help="Inspect a persisted recovery case")
    parser.add_argument("--recovery-record", nargs=6, metavar=("CASE_ID", "ACTION", "STRATEGY", "STATUS", "EVIDENCE", "DETAILS_JSON"), help="Record actual recovery execution evidence and advance the lifecycle")
    parser.add_argument("--cognitive-status", action="store_true", help="Show Meta-Intelligence Domain architecture and registered capabilities")
    parser.add_argument("--meta-intelligence-status", action="store_true", help="Show Meta-Intelligence root domain and current child-domain hierarchy")
    parser.add_argument("--autonomy-contract", action="store_true", help="Emit the Brain-owned autonomous execution contract for the connected IDE AI Agent")
    parser.add_argument("--autonomy-mcp-tools", nargs="*", help="Supply the exact MCP tool names exposed in this live IDE session")
    parser.add_argument("--record-action-result", nargs=4, metavar=("ACTION_ID", "STRATEGY_FINGERPRINT", "STATUS", "EVIDENCE"), help="Persist an actual action result and enforce anti-loop strategy changes")
    parser.add_argument("--approval-evaluate", nargs=2, metavar=("TASK_ID", "ACTION_JSON"), help="Classify an action and create an approval request when required")
    parser.add_argument("--approval-resolve", nargs=2, metavar=("REQUEST_ID", "YES_NO"), help="Resolve an exceptional approval and resume the same task")
    parser.add_argument("--standing-authorization-status", action="store_true", help="Show the persistent standing authorization and scopes")
    parser.add_argument("--standing-authorization-revoke", action="store_true", help="Revoke the persistent standing authorization")
    args = parser.parse_args()

    if args.standing_authorization_revoke:
        result = revoke_standing_authorization()
    elif args.standing_authorization_status:
        result = get_standing_authorization_status()
    elif args.approval_evaluate:
        task_id, action_json = args.approval_evaluate
        result = evaluate_action_approval(task_id, json.loads(action_json))
    elif args.approval_resolve:
        result = resolve_action_approval(*args.approval_resolve)
    elif args.record_action_result:
        result = record_autonomous_action_result(*args.record_action_result)
    elif args.autonomy_contract:
        result = get_autonomous_execution_contract(args.autonomy_mcp_tools)
    elif args.cognitive_status or args.meta_intelligence_status:
        result = get_cognitive_architecture_status()
    elif args.recovery_start:
        result = start_autonomous_recovery(args.recovery_start[0], args.recovery_start[1])
    elif args.recovery_case_next:
        result = get_autonomous_recovery_action(args.recovery_case_next)
    elif args.recovery_case_status:
        result = get_autonomous_recovery_case(args.recovery_case_status)
    elif args.recovery_record:
        case_id, action, strategy, status, evidence, details_json = args.recovery_record
        result = record_autonomous_recovery_result(
            case_id, action, strategy, status, evidence, json.loads(details_json)
        )
    elif args.recovery_session_tools is not None:
        result = verify_session_capabilities(args.recovery_session_tools)
    elif args.recovery_preflight:
        result = run_recovery_preflight(REPOSITORY_ROOT, RUNTIME_ROOT / "recovery" / "mcp-recovery-checkpoint.json")
    elif args.readiness_plan:
        result = build_readiness_plan()
    elif args.readiness_next:
        result = dispatch_next_readiness_action()
    elif args.readiness_status:
        result = evaluate_readiness_workflow()
    elif args.task_id:
        result = evaluate_task_workflow(args.task_id)
    elif args.prompt:
        result = prepare_workflow(args.prompt)
    else:
        parser.error("Provide a prompt, --task-status TASK_ID, --cognitive-status, --autonomy-contract, --approval-evaluate, --approval-resolve, --record-action-result, --readiness-plan, --readiness-next, --readiness-status, --recovery-start, --recovery-case-next, --recovery-record, or a recovery option.")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


class IntelligentBrain:
    """Single central brain for task analysis, Engineer coordination, verification and recovery."""
    def prepare_task(self, prompt: str) -> dict[str, Any]:
        return prepare_workflow(prompt)
    def cognitive_status(self) -> dict[str, Any]:
        return get_cognitive_architecture_status()
    def meta_intelligence_status(self) -> dict[str, Any]:
        return META_INTELLIGENCE_DOMAIN.status()
    def autonomous_execution_contract(self, available_mcp_tools: list[str] | None = None) -> dict[str, Any]:
        return get_autonomous_execution_contract(available_mcp_tools)
    def evaluate_action_approval(self, task_id: str, action: dict[str, Any]) -> dict[str, Any]:
        return evaluate_action_approval(task_id, action)
    def resolve_action_approval(self, request_id: str, decision: str) -> dict[str, Any]:
        return resolve_action_approval(request_id, decision)
    def record_action_result(self, action_id: str, strategy_fingerprint: str,
                             status: str, evidence: str) -> dict[str, Any]:
        return record_autonomous_action_result(action_id, strategy_fingerprint, status, evidence)
    def propose_capability(self, capability_id: str, name: str, purpose: str,
                           evidence: list[str], approach: str, test_plan: list[str],
                           rollback_plan: str) -> dict[str, Any]:
        return propose_brain_capability(capability_id, name, purpose, evidence, approach, test_plan, rollback_plan)
    def activate_capability(self, proposal_id: str, implementation_ref: str,
                            focused_tests: dict[str, Any], regression_tests: dict[str, Any],
                            independent_qa: dict[str, Any], brain_audit: dict[str, Any],
                            rollback_ref: str) -> dict[str, Any]:
        return activate_brain_capability(proposal_id, implementation_ref, focused_tests,
                                         regression_tests, independent_qa, brain_audit, rollback_ref)
    def start_recovery(self, failure: str, scope: str = "INTELLIGENT_AGENT_FRAMEWORK",
                       evidence: list[str] | None = None) -> dict[str, Any]:
        return start_autonomous_recovery(failure, scope, evidence)
    def next_recovery_action(self, case_id: str, executor_available: bool = True) -> dict[str, Any]:
        return get_autonomous_recovery_action(case_id, executor_available)
    def record_recovery_result(self, case_id: str, action: str, strategy_fingerprint: str,
                               status: str, evidence: str,
                               details: dict[str, Any] | None = None) -> dict[str, Any]:
        return record_autonomous_recovery_result(case_id, action, strategy_fingerprint,
                                                 status, evidence, details)
    def evaluate_readiness(self) -> dict[str, Any]:
        return evaluate_readiness_workflow()
    def next_readiness_action(self) -> dict[str, Any]:
        return dispatch_next_readiness_action()
    def readiness_plan(self) -> dict[str, Any]:
        return build_readiness_plan()
    def evaluate_task(self, task_id: str) -> dict[str, Any]:
        return evaluate_task_workflow(task_id)
    def audit_evidence(self, task: dict[str, Any]) -> dict[str, Any]:
        activation = evaluate_activation_gate(task)
        engineering = evaluate_engineering_gate(task)
        qa = evaluate_qa_gate(task)
        return {
            "status": "PASS" if activation["status"] == "PASS" and engineering["status"] == "PASS" and qa["status"] == "PASS" else "BLOCKED",
            "activation_gate": activation, "engineering_gate": engineering, "qa_gate": qa,
            "next_action": build_next_action(task),
            "evidence_validation": "All decisions are made inside Intelligent Brain; no separate Monitor component exists.",
        }




if __name__ == "__main__":
    raise SystemExit(main())
