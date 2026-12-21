"""Intelligent Agent MCP Server.

This process is the MCP connection and controlled-capability gateway. It exposes
workspace capabilities, atomic task-file ownership claims and raw evidence supplied
by the connected IDE AI Agent. Intelligent Brain owns all task orchestration, Engineer
activation, assessment gates, task state and evidence decisions. The server never
plans, routes Engineers, sequences work or decides task completion, and never creates
Task Final Report files.
"""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from threading import RLock

from mcp.server.fastmcp import FastMCP

SERVER_NAME = "Intelligent Agent"
PROTOCOL_INTERFACE_VERSION = "2.2.0"
MCP_SERVER_DIR = Path(__file__).resolve().parent
AGENT_ROOT = Path(
    os.environ.get(
        "INTELLIGENT_AGENT_ROOT",
        os.environ.get("INTELLIGENT_SYSTEM_ROOT", str(MCP_SERVER_DIR.parent)),
    )
).expanduser().resolve()
REPOSITORY_ROOT = AGENT_ROOT.parent
ENGINEERS_DIR = (AGENT_ROOT / "Engineer Team").resolve()
RUNTIME_DIR = (MCP_SERVER_DIR / "runtime").resolve()
BRAIN_RUNTIME_DIR = (AGENT_ROOT / "Intelligent Brain" / "runtime").resolve()
SESSION_PATH = BRAIN_RUNTIME_DIR / "state" / "mcp_evidence.json"
LEGACY_SESSION_PATH = RUNTIME_DIR / "session.json"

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

mcp = FastMCP(SERVER_NAME)
SESSION_LOCK = RLock()


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _empty_session() -> dict[str, Any]:
    return {
        "agent_connection": None,
        "local_audit": None,
        "engineer_checks": {},
        "runtime_checks": {},
        "runtime_check_history": {},
        "runtime_check_attempts": {},
        "tasks": {},
    }


def _load_session() -> dict[str, Any]:
    try:
        source = SESSION_PATH if SESSION_PATH.is_file() else LEGACY_SESSION_PATH
        value = json.loads(source.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            return _empty_session()
        defaults = _empty_session()
        for key, default in defaults.items():
            if not isinstance(value.get(key), type(default)):
                value[key] = default
        # A saved handshake is never proof of a current live MCP client.
        value["agent_connection"] = None
        return value
    except (OSError, ValueError, TypeError):
        return _empty_session()


SESSION = _load_session()


def _save_session() -> None:
    # Parallel Engineer report submissions share one MCP session file.
    # Serialize the snapshot/write/replace so concurrent activations cannot overwrite
    # one another or race on the same temporary filename.
    with SESSION_LOCK:
        SESSION_PATH.parent.mkdir(parents=True, exist_ok=True)
        temporary = SESSION_PATH.with_suffix(".tmp")
        temporary.write_text(json.dumps(SESSION, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(temporary, SESSION_PATH)


def _safe_child(base: Path, *parts: str) -> Path:
    root = base.resolve()
    candidate = root.joinpath(*parts).resolve()
    if not candidate.is_relative_to(root):
        raise ValueError("Requested path resolves outside its permitted directory.")
    return candidate


def _engineer_instruction_path(name: str) -> Path:
    if name not in ENGINEER_NAMES:
        raise ValueError(f"Unknown Engineer role: {name}")
    return _safe_child(ENGINEERS_DIR, name, "Identity", "Instruction.md")


def _task(task_id: str) -> dict[str, Any]:
    normalized = task_id.strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", normalized):
        raise ValueError("task_id must contain only letters, numbers, dot, underscore, or hyphen.")
    task = SESSION["tasks"].get(normalized)
    if task is None:
        raise KeyError(f"Task not found: {normalized}")
    return task


def _all_25_activations_valid(task: dict[str, Any]) -> bool:
    latest: dict[str, dict[str, Any]] = {}
    for item in task.get("activities", []):
        if isinstance(item, dict) and item.get("stage") == "activation" and item.get("actor") in ENGINEER_NAMES:
            latest[item["actor"]] = item
    return all(
        role in latest and str(latest[role].get("status", "")).upper() == "PASS"
        and bool(str(latest[role].get("evidence", "")).strip())
        for role in ENGINEER_NAMES
    )


def _all_25_assessments_valid(task: dict[str, Any]) -> bool:
    latest: dict[str, dict[str, Any]] = {}
    for item in task.get("activities", []):
        if isinstance(item, dict) and item.get("stage") == "assessment" and item.get("actor") in ENGINEER_NAMES:
            latest[item["actor"]] = item
    for role in ENGINEER_NAMES:
        item = latest.get(role)
        if not isinstance(item, dict) or str(item.get("status", "")).upper() != "PASS":
            return False
        try:
            payload = json.loads(item.get("evidence", ""))
        except (TypeError, ValueError):
            return False
        if (not isinstance(payload, dict)
                or payload.get("decision") not in {"APPLICABLE", "NOT_APPLICABLE"}
                or not all(isinstance(payload.get(key), list) for key in
                           ("findings", "risks", "missing_requirements", "improvement_proposals"))):
            return False
        if payload.get("decision") == "NOT_APPLICABLE" and not str(payload.get("rationale", "")).strip():
            return False
        if role in ENGINEER_NAMES[:23] and payload.get("decision") == "APPLICABLE":
            if (not isinstance(payload.get("technical_plan"), list) or not payload["technical_plan"]
                    or not isinstance(payload.get("planned_files"), list)
                    or not isinstance(payload.get("execution_dependencies"), list)):
                return False
    return True


@mcp.tool()
def autonomous_workflow_contract() -> dict[str, Any]:
    """Start the Intelligent Agent-coordinated readiness workflow. The connected AI client MUST execute the verification sequence and continue until READY or a genuine external blocker; merely printing this contract is not completion."""
    protocol_path = AGENT_ROOT / "Configuration" / "Autonomous Execution Protocol.md"
    protocol = protocol_path.read_text(encoding="utf-8") if protocol_path.is_file() else ""
    return {
        "status": "GATEWAY_METADATA",
        "mcp_server_role": "MCP connection and authorized host-capability gateway only",
        "orchestration_owner": "Intelligent Brain",
        "policy_source": "Intelligent Agent/Intelligent Brain/README.md",
        "workflow_policy_embedded": False,
        "required_mcp_sequence": ["verify_agent_connection", "system_status", "get_system_capabilities", "list_engineers", "run_readiness_audit", "get_engineer_instructions", "record_engineer_activation", "record_runtime_check", "get_readiness_report", "tool_manager_cleanup_audit"],
        "note": "Gateway metadata only. Intelligent Brain owns task-brief analysis, all-25 activation, final 25/25 assessment gate, dependency-graph coordination and per-deliverable execution clearance; each APPLICABLE Engineer owns its technical plan and execution_dependencies. MCP enforces the 25-activation and 25-assessment gates before READY_TO_START clearance, file claims, self-tests and task-mutating workspace operations; it validates the Brain's recorded clearance but does not decide applicability, dependencies or workflow order. Brain owns task-state decisions, QA, recovery and completion."
    }


@mcp.tool()
def system_status() -> dict[str, Any]:
    """Return the current MCP process, profile inventory and live handshake status."""
    present = [name for name in ENGINEER_NAMES if _engineer_instruction_path(name).is_file()]
    return {
        "server": SERVER_NAME,
        "interface_version": PROTOCOL_INTERFACE_VERSION,
        "transport": "stdio",
        "status": "MCP_SERVER_READY",
        "execution_enabled": True,
        "permission_model": "one_time_brain_standing_grant_plus_bounded_mcp_host_scopes_and_fail_closed_25_of_25_gate",
        "agent_connection": "CONNECTED" if SESSION["agent_connection"] else "NOT_VERIFIED",
        "engineer_roles_defined": len(ENGINEER_NAMES),
        "engineer_instruction_files_present": len(present),
        "engineer_instruction_files_missing": [name for name in ENGINEER_NAMES if name not in present],
        "stored_task_records": len(SESSION["tasks"]),
        "coordination_model": "MCP provides the connection and controlled workspace capabilities; Intelligent Brain owns all coordination and workflow decisions.",
    }


@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Describe the actual tools and execution boundary of this MCP server."""
    return {
        "available_tools": [
            "system_status", "get_system_capabilities", "list_engineers", "get_engineer_instructions",
            "verify_agent_connection", "run_readiness_audit", "record_engineer_activation",
            "record_runtime_check", "get_readiness_report", "start_task", "record_agent_activity",
            "record_automation_qa", "record_manual_qa", "submit_engineer_report", "claim_task_file", "release_task_file", "record_host_operation", "get_workflow_status",
            "workspace_overview", "workspace_list_files", "workspace_read_file",
            "workspace_write_file", "discover_tools", "run_project_command", "launch_project_application", "install_python_packages", "tool_manager_cleanup_audit", "tool_manager_cleanup_plan",
            "autonomous_workflow_contract",
            "permission_status", "request_permission",
        ],
        "engineer_count": len(ENGINEER_NAMES),
        "qa_roles": ["QA Automation Engineer", "QA Testing Engineer"],
        "execution_boundary": (
            "The MCP server is a universal tool and permission gateway. Compatible MCP clients connect directly; "
            "no per-agent adapter is required. The connected AI Agent provides reasoning. Missing permissions "
            "use pre-authorized project scopes; other missing scopes create explicit user approval requests. The server never grants access beyond its declared policy."
        ),
        "coordination_owner": "Intelligent Agent",
        "reasoning_and_host_execution_owner": "Connected IDE AI Agent",
        "file_ownership_tools": ["claim_task_file", "release_task_file"],
        "server_role": "MCP connection, tool discovery, permission-gated workspace access, and passive raw evidence storage only; no workflow or readiness decisions.",
    }


@mcp.tool()
def list_engineers() -> dict[str, Any]:
    """List the fixed 25 Engineer roles and identify available instruction files."""
    present = [name for name in ENGINEER_NAMES if _engineer_instruction_path(name).is_file()]
    return {
        "total": len(ENGINEER_NAMES),
        "engineers": ENGINEER_NAMES,
        "profiles_present": present,
        "profiles_missing": [name for name in ENGINEER_NAMES if name not in present],
        "instruction_path": "Identity/Instruction.md",
    }


@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> str:
    """Return only the selected Engineer's authoritative profile; no workflow policy is injected by MCP."""
    path = _engineer_instruction_path(engineer_name)
    if not path.is_file():
        return f"Instruction file not found for {engineer_name}: {path}"
    return path.read_text(encoding="utf-8")


@mcp.tool()
def verify_agent_connection(client_name: str) -> dict[str, Any]:
    """Record a successful live MCP request/response from a connected AI Agent."""
    name = client_name.strip()
    if not name:
        raise ValueError("client_name must not be empty.")
    result = {
        "status": "PASS", "client_name": name, "server": SERVER_NAME,
        "interface_version": PROTOCOL_INTERFACE_VERSION,
        "verified_at": _now(), "proof": "Returned by a live MCP tool invocation.",
    }
    SESSION["agent_connection"] = result
    _save_session()
    return result


@mcp.tool()
def record_engineer_activation(engineer_name: str, execution_id: str, activation_status: str,
                               inspection: dict[str, Any], findings: list[str],
                               actions: list[str], checks: list[dict[str, Any]],
                               status: str = "PASS") -> dict[str, Any]:
    """Store one Engineer's individual readiness inspection evidence; no workflow decision is made here."""
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    if SESSION["agent_connection"] is None:
        raise RuntimeError("A live MCP connection must be verified first.")
    normalized = status.strip().upper()
    activation = activation_status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("status must be PASS, FAIL, or BLOCKED.")
    if activation not in {"ACTIVATED", "ACTIVATION_FAILED"}:
        raise ValueError("activation_status must be ACTIVATED or ACTIVATION_FAILED.")
    if (not execution_id.strip() or not isinstance(inspection, dict)
            or inspection.get("domain") != engineer_name
            or not isinstance(inspection.get("inspected_paths"), list) or not inspection.get("inspected_paths")
            or not isinstance(inspection.get("existing_assets"), list)
            or not isinstance(inspection.get("missing_items"), list)
            or not isinstance(findings, list) or not findings
            or not all(isinstance(x, str) and x.strip() for x in findings)
            or not isinstance(actions, list) or not actions
            or not all(isinstance(x, str) and x.strip() for x in actions)):
        raise ValueError("A unique execution_id, role-specific inspection inventory, findings and actions are required.")
    if not isinstance(checks, list) or not checks:
        raise ValueError("Role-specific checks with evidence are required.")
    if any(not isinstance(x, dict) or not str(x.get("name", "")).strip()
           or x.get("result") not in {"PASS", "FAIL", "BLOCKED"}
           or not str(x.get("evidence", "")).strip() for x in checks):
        raise ValueError("Each check requires name, PASS/FAIL/BLOCKED result and inspectable evidence.")
    required = {"profile_read", "activation", "domain_inspection", "findings_reported", "no_project_changes"}
    if not required.issubset({x["name"] for x in checks if isinstance(x, dict)}):
        raise ValueError("Each report must prove profile_read, activation, domain_inspection, findings_reported and no_project_changes.")
    if normalized == "PASS" and activation != "ACTIVATED":
        raise ValueError("A passing activation record must declare ACTIVATED.")
    item = {
        "status": normalized,
        "recorded_at": _now(),
        "evidence": json.dumps({
            "role": engineer_name, "result": normalized, "execution_id": execution_id.strip(),
            "activation_status": activation, "inspection": inspection, "findings": findings,
            "actions": actions, "checks": checks,
            "mode": "READINESS_ONLY", "development_work_performed": False
        }, ensure_ascii=False)
    }
    with SESSION_LOCK:
        SESSION["engineer_checks"][engineer_name] = item
        _save_session()
    return {"engineer": engineer_name, "activation_status": activation, "status": normalized,
            "recorded_at": item["recorded_at"], "inspection_recorded": True,
            "findings_count": len(findings), "mode": "READINESS_ONLY",
            "development_work_performed": False}

@mcp.tool()
def run_readiness_audit() -> dict[str, Any]:
    """Check the real standalone MCP and 25-Engineer profile structure."""
    checks = []
    checks.append({"check": "intelligent_agent_root_exists", "status": "PASS" if AGENT_ROOT.is_dir() else "FAIL", "evidence": str(AGENT_ROOT)})
    checks.append({"check": "engineer_team_exists", "status": "PASS" if ENGINEERS_DIR.is_dir() else "FAIL", "evidence": str(ENGINEERS_DIR)})
    for role in ENGINEER_NAMES:
        path = _engineer_instruction_path(role)
        checks.append({"check": f"instruction:{role}", "status": "PASS" if path.is_file() else "FAIL", "evidence": str(path)})
    missing = [item["check"] for item in checks if item["status"] != "PASS"]
    result = {
        "status": "PASS" if not missing else "FAIL",
        "checked_at": _now(),
        "engineer_profiles_required": len(ENGINEER_NAMES),
        "engineer_profiles_present": sum(1 for role in ENGINEER_NAMES if _engineer_instruction_path(role).is_file()),
        "checks_passed": len(checks) - len(missing),
        "checks_total": len(checks),
        "failures": missing,
        "checks": checks,
        "scope": "Local structure and instruction-file audit only; not a live IDE execution or GUI test.",
    }
    SESSION["local_audit"] = result
    _save_session()
    return result


@mcp.tool()
def record_runtime_check(check_name: str, status: str, evidence: str) -> dict[str, Any]:
    """Record evidence for an actual integration/runtime check."""
    if SESSION["agent_connection"] is None:
        raise RuntimeError("Call verify_agent_connection before recording runtime checks.")
    if check_name not in REQUIRED_RUNTIME_CHECKS:
        raise ValueError("Unknown check. Allowed: " + ", ".join(REQUIRED_RUNTIME_CHECKS))
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}:
        raise ValueError("Invalid status.")
    if not evidence.strip():
        raise ValueError("Evidence is required.")
    if normalized == "NOT_APPLICABLE" and check_name not in {"qa_testing", "desktop_application_launch_and_gui_smoke_test"}:
        raise ValueError("NOT_APPLICABLE is allowed only for QA Testing or desktop GUI checks when discovery proves no runnable target exists.")
    attempts = SESSION.setdefault("runtime_check_attempts", {})
    history = SESSION.setdefault("runtime_check_history", {})
    try:
        previous_attempts = int(attempts.get(check_name, 0))
    except (TypeError, ValueError):
        previous_attempts = 0
    attempt_number = max(0, previous_attempts) + 1
    item = {"name": check_name, "status": normalized, "evidence": evidence.strip(),
            "recorded_at": _now(), "attempt_number": attempt_number}
    attempts[check_name] = attempt_number
    history_items = history.get(check_name, [])
    if not isinstance(history_items, list):
        history_items = []
    history_items.append(item)
    # Keep a rolling diagnostic window without imposing a retry limit.
    history[check_name] = history_items[-100:]
    SESSION["runtime_checks"][check_name] = item
    _save_session()
    return {**item, "total_attempts": attempt_number, "history_retained": len(history[check_name])}


@mcp.tool()
def get_readiness_report() -> dict[str, Any]:
    """Return raw readiness evidence; Intelligent Brain makes the readiness decision."""
    return {
        "local_audit": SESSION["local_audit"],
        "agent_connection": SESSION["agent_connection"],
        "runtime_checks": [SESSION["runtime_checks"][n] for n in REQUIRED_RUNTIME_CHECKS if n in SESSION["runtime_checks"]],
        "runtime_check_history": SESSION.get("runtime_check_history", {}),
        "runtime_check_attempts": SESSION.get("runtime_check_attempts", {}),
        "engineer_profiles_required": len(ENGINEER_NAMES),
        "engineer_roles_required": len(ENGINEER_NAMES),
        "engineer_profiles_present": sum(1 for role in ENGINEER_NAMES if _engineer_instruction_path(role).is_file()),
        "engineer_activations": SESSION["engineer_checks"],
        "engineers_activated": sum(1 for role in ENGINEER_NAMES if role in SESSION["engineer_checks"] and SESSION["engineer_checks"][role].get("status") == "PASS"),
        "runtime_checks_required": list(REQUIRED_RUNTIME_CHECKS),
        "note": "Raw evidence only. Intelligent Brain evaluates the readiness gate; this MCP gateway does not declare Development Ready.",
    }

@mcp.tool()
def start_task(task_id: str, user_prompt: str, selected_engineers: list[str] | None = None) -> dict[str, Any]:
    """Create task evidence for all 25 activated roles and the 23 autonomous implementation-domain Engineers."""
    normalized = task_id.strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", normalized):
        raise ValueError("Invalid task_id.")
    if SESSION["agent_connection"] is None:
        raise RuntimeError("Call verify_agent_connection before starting a task.")
    if not user_prompt.strip():
        raise ValueError("user_prompt must not be empty.")
    domain_engineers = ENGINEER_NAMES[:23]
    selected = list(domain_engineers)
    if selected_engineers is not None and selected_engineers != selected:
        raise ValueError("Every normal development task must retain all 23 Domain Engineers in canonical order as possible domain contributors; do not preselect relevant Engineers.")
    if normalized in SESSION["tasks"]:
        raise ValueError("Task already exists; use get_workflow_status to inspect it.")
    item = {
        "task_id": normalized, "user_prompt": user_prompt.strip(),
        "created_at": _now(), "selected_engineers": selected, "activated_engineers": list(ENGINEER_NAMES), "activities": [],
        "engineer_assessments": [], "engineer_self_tests": {}, "engineer_reports": {}, "file_ownership": {}, "host_operations": [],
        "qa": {"automation": None, "manual": None},
    }
    SESSION["tasks"][normalized] = item
    _save_session()
    return {"status": "ACTIVATION_REQUIRED", "phase": "FULL_TEAM_ACTIVATION_AND_INDEPENDENT_ASSESSMENT", "assessment_policy": "GLOBAL_25_OF_25_BEFORE_IMPLEMENTATION; THEN_DEPENDENCY_CLEARANCE_PER_DELIVERABLE", "task_id": normalized, "selected_engineers": selected,
            "activated_domain_engineers": selected, "qa_engineers_for_final_verification": ENGINEER_NAMES[23:],
            "activated_engineer_count": len(ENGINEER_NAMES), "required_activation_responses": len(ENGINEER_NAMES), "required_engineer_reports": len(selected),
            "note": "All 25 Engineers receive the same brief and activate. Each APPLICABLE Domain Engineer must provide its own technical_plan, planned_files list and explicit execution_dependencies. Intelligent Agent coordinates plans and issues per-deliverable READY_TO_START clearance before implementation; independent deliverables may run in parallel and dependent deliverables wait for named prerequisites. No implementation clearance may be issued until all 25 independent assessments have been collected and validated (25/25 global start gate); Brain then coordinates per-deliverable READY_TO_START clearance. All 25 assessments are revalidated before final QA/completion. QA Engineers assess scope during activation and perform independent final QA after domain work. MCP stores evidence only."}


@mcp.tool()
def record_agent_activity(task_id: str, stage: str, engineer_name: str, status: str, summary: str, evidence: str) -> dict[str, Any]:
    """Store raw task activity; Intelligent Agent orchestrates and Intelligent Brain audits evidence."""
    task = _task(task_id)
    if stage not in {"activation", "assessment", "execution", "self_test", "coordination"}:
        raise ValueError("stage must be activation, assessment, execution, self_test, or coordination.")
    if engineer_name not in ENGINEER_NAMES and engineer_name not in {"AI Agent", "Intelligent Brain"}:
        raise ValueError("Unknown Engineer role or actor.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE", "NOT_APPLICABLE"}:
        raise ValueError("Invalid activity status.")
    if not summary.strip() or not evidence.strip():
        raise ValueError("Both summary and evidence are required.")
    selected = task.get("selected_engineers", ENGINEER_NAMES[:23])
    activated = task.get("activated_engineers", ENGINEER_NAMES)
    if stage in {"execution", "self_test"}:
        if not _all_25_activations_valid(task):
            raise PermissionError("GLOBAL_ACTIVATION_GATE_REQUIRED: all 25 Engineers must be activated before implementation.")
        if not _all_25_assessments_valid(task):
            raise PermissionError("GLOBAL_ASSESSMENT_GATE_REQUIRED: all 25 independent assessments must pass before implementation.")
    if stage in {"activation", "assessment"} and engineer_name not in activated:
        raise ValueError(f"{engineer_name} is not activated for this task.")
    own_activation = any(item.get("stage") == "activation" and item.get("actor") == engineer_name
                         and item.get("status") == "PASS" and str(item.get("evidence", "")).strip()
                         for item in task.get("activities", []))
    if stage == "assessment" and not own_activation:
        raise RuntimeError("ENGINEER_ACTIVATION_REQUIRED: acknowledge your role activation before submitting an assessment.")
    own_assessment = None
    for item in task.get("activities", []):
        if item.get("stage") == "assessment" and item.get("actor") == engineer_name and item.get("status") == "PASS":
            try:
                own_assessment = json.loads(item.get("evidence", "{}"))
            except (TypeError, ValueError):
                own_assessment = None
    if stage == "self_test":
        if engineer_name not in selected:
            raise ValueError(f"{engineer_name} is not an implementation-domain Engineer for this task.")
        if not own_activation:
            raise RuntimeError("ENGINEER_ACTIVATION_REQUIRED: acknowledge your role activation before self-testing.")
        if not isinstance(own_assessment, dict) or own_assessment.get("decision") != "APPLICABLE" or not own_assessment.get("technical_plan"):
            raise RuntimeError("ENGINEER_START_BLOCKED: this Engineer needs its own valid APPLICABLE assessment and non-empty technical_plan before self-testing.")
        activities = task.get("activities", [])
        latest_assessment_index = max(
            (index for index, item in enumerate(activities)
             if item.get("stage") == "assessment" and item.get("actor") == engineer_name),
            default=-1,
        )
        latest_clearance, latest_clearance_index = None, -1
        for index, item in enumerate(activities):
            if item.get("stage") != "coordination" or item.get("actor") != "Intelligent Brain":
                continue
            try:
                candidate = json.loads(item.get("evidence", "{}"))
            except (TypeError, ValueError):
                continue
            if isinstance(candidate, dict) and candidate.get("engineer") == engineer_name:
                latest_clearance, latest_clearance_index = candidate, index
        has_execution_clearance = (
            latest_clearance_index > latest_assessment_index
            and isinstance(latest_clearance, dict)
            and latest_clearance.get("decision") == "READY_TO_START"
            and latest_clearance.get("execution_dependencies") is not None
        )
        if not has_execution_clearance:
            raise PermissionError("EXECUTION_CLEARANCE_REQUIRED: Engineer self-testing cannot be recorded before Intelligent Brain grants READY_TO_START clearance.")

    if stage == "coordination":
        if engineer_name != "Intelligent Brain":
            raise PermissionError("Only Intelligent Brain may record execution-clearance decisions.")
        try:
            clearance = json.loads(evidence)
        except (TypeError, ValueError):
            raise ValueError("Coordination evidence must be a structured JSON object.")
        if not isinstance(clearance, dict) or clearance.get("decision") not in {
                "READY_TO_START", "WAITING_FOR_DEPENDENCIES", "BLOCKED"}:
            raise ValueError("Coordination evidence must declare READY_TO_START, WAITING_FOR_DEPENDENCIES, or BLOCKED.")
        if clearance.get("decision") == "READY_TO_START":
            if not _all_25_activations_valid(task):
                raise PermissionError("GLOBAL_ACTIVATION_GATE_REQUIRED: Brain cannot issue implementation clearance before all 25 activations.")
            if not _all_25_assessments_valid(task):
                raise PermissionError("GLOBAL_ASSESSMENT_GATE_REQUIRED: Brain cannot issue implementation clearance before all 25 assessments pass.")
        target = clearance.get("engineer")
        approved_files = clearance.get("approved_files", [])
        dependencies = clearance.get("execution_dependencies")
        if target not in selected or not isinstance(approved_files, list) or not all(
                isinstance(item, str) and item.strip() for item in approved_files):
            raise ValueError("Execution clearance must identify a selected Domain Engineer and safe approved_files list.")
        if not isinstance(dependencies, list):
            raise ValueError("Execution clearance must preserve the Engineer's explicit execution_dependencies list.")
        target_assessment = None
        for activity in task.get("activities", []):
            if activity.get("stage") == "assessment" and activity.get("actor") == target and activity.get("status") == "PASS":
                try:
                    target_assessment = json.loads(activity.get("evidence", "{}"))
                except (TypeError, ValueError):
                    target_assessment = None
        declared_dependencies = target_assessment.get("execution_dependencies", []) if isinstance(target_assessment, dict) else []
        planned_files = target_assessment.get("planned_files", []) if isinstance(target_assessment, dict) else []
        if (not isinstance(declared_dependencies, list)
                or not all(dependency in dependencies for dependency in declared_dependencies)):
            raise PermissionError("Execution clearance cannot omit or rewrite the Engineer's declared execution_dependencies.")
        if not isinstance(planned_files, list) or not set(approved_files).issubset(set(planned_files)):
            raise PermissionError("Execution clearance cannot approve files outside the Engineer's declared planned_files.")

        if clearance.get("decision") == "READY_TO_START" and normalized != "PASS":
            raise ValueError("READY_TO_START clearance must be recorded with PASS status.")
        if clearance.get("decision") != "READY_TO_START" and normalized == "PASS":
            raise ValueError("Waiting or blocked coordination cannot be recorded as PASS.")
    if stage == "assessment":
        try:
            assessment = json.loads(evidence)
        except (TypeError, ValueError):
            raise ValueError("Assessment evidence must be a structured JSON object.")
        if (not isinstance(assessment, dict)
                or assessment.get("decision") not in {"APPLICABLE", "NOT_APPLICABLE"}
                or not all(isinstance(assessment.get(key), list) for key in ("findings", "risks", "missing_requirements", "improvement_proposals"))
                or (engineer_name not in ENGINEER_NAMES[23:] and assessment.get("decision") == "APPLICABLE"
                    and (not isinstance(assessment.get("technical_plan"), list) or not assessment.get("technical_plan")
                         or not isinstance(assessment.get("execution_dependencies"), list)
                         or not isinstance(assessment.get("planned_files"), list)
                         or not all(isinstance(item, str) and item.strip() for item in assessment.get("planned_files", []))))):
            raise ValueError("Assessment must include decision, findings, risks, missing_requirements, improvement_proposals, and for APPLICABLE Domain Engineers a non-empty technical_plan, planned_files list and explicit execution_dependencies list.")
        if normalized != "PASS":
            raise ValueError("An assessment only counts toward the final 25/25 assessment gate when status is PASS.")
        if engineer_name not in task["engineer_assessments"]:
            task["engineer_assessments"].append(engineer_name)
    record = {"stage": stage, "actor": engineer_name, "status": normalized, "summary": summary.strip(), "evidence": evidence.strip(), "recorded_at": _now()}
    task["activities"].append(record)
    if stage == "self_test":
        task.setdefault("engineer_self_tests", {})[engineer_name] = record
    _save_session()
    return {"recorded": True, "task_id": task_id, "assessment_count": len(task["engineer_assessments"]),
            "selected_engineers_required": len(selected), "activity": record,
            "note": "Evidence storage only; Intelligent Agent owns orchestration and Intelligent Brain owns governance decisions."}


@mcp.tool()
def submit_engineer_report(
    task_id: str, engineer_name: str, status: str, completed_work: str,
    files_changed: list[str], self_test_outcome: str, self_test_checks: list[str],
    self_test_evidence: list[str], evidence: list[str], domain_scope: dict[str, Any],
    issues: list[str] | None = None, rationale: str = "",
) -> dict[str, Any]:
    """Submit a Domain Engineer structured work report to Intelligent Agent via MCP."""
    task = _task(task_id)
    own_assessment = None
    for item in task.get("activities", []):
        if item.get("stage") == "assessment" and item.get("actor") == engineer_name and item.get("status") == "PASS":
            try: own_assessment = json.loads(item.get("evidence", "{}"))
            except (TypeError, ValueError): own_assessment = None
    if not isinstance(own_assessment, dict):
        raise RuntimeError("ENGINEER_START_BLOCKED: submit your own valid domain assessment before reporting implementation.")
    own_activation = any(item.get("stage") == "activation" and item.get("actor") == engineer_name
                         and item.get("status") == "PASS" and str(item.get("evidence", "")).strip()
                         for item in task.get("activities", []))
    if not own_activation:
        raise RuntimeError("ENGINEER_ACTIVATION_REQUIRED: acknowledge your role activation before reporting implementation.")
    decisions = {engineer_name: own_assessment.get("decision")}
    if engineer_name not in task.get("selected_engineers", []):
        raise ValueError("Only an activated Domain Engineer may submit this task report.")
    if engineer_name not in ENGINEER_NAMES[:23]:
        raise ValueError("Only one of the 23 Domain Engineers may submit an engineering report.")
    if decisions.get(engineer_name) == "NOT_APPLICABLE" and status.strip().upper() not in {"NOT_APPLICABLE", "NO_CHANGE"}:
        raise ValueError("NOT_APPLICABLE assessment forbids implementation or a PASS implementation report.")
    if decisions.get(engineer_name) == "APPLICABLE" and status.strip().upper() in {"NOT_APPLICABLE", "NO_CHANGE"}:
        raise ValueError("APPLICABLE assessment requires implementation or a concrete BLOCKED/FAIL report, not NOT_APPLICABLE.")
    if decisions.get(engineer_name) == "APPLICABLE" and (not isinstance(own_assessment.get("technical_plan"), list) or not own_assessment.get("technical_plan")):
        raise RuntimeError("ENGINEER_START_BLOCKED: APPLICABLE work requires this Engineer's non-empty technical_plan.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE", "NOT_APPLICABLE"}:
        raise ValueError("Invalid Engineer report status.")
    if normalized not in {"NO_CHANGE", "NOT_APPLICABLE"} and not evidence:
        raise ValueError("Every implementation or failure report requires evidence.")
    if normalized == "PASS":
        if not completed_work.strip() or self_test_outcome.strip().upper() != "PASS":
            raise ValueError("PASS requires completed_work and a passing self-test.")
        if not self_test_checks or not self_test_evidence or not evidence:
            raise ValueError("PASS requires executed self-test checks and evidence.")
    if normalized in {"NO_CHANGE", "NOT_APPLICABLE"} and not rationale.strip():
        raise ValueError(f"{normalized} requires a domain-applicability rationale.")
    if not isinstance(domain_scope, dict):
        raise ValueError("domain_scope must be an explicit object.")
    if domain_scope.get("assigned_domain") != engineer_name:
        raise ValueError("domain_scope.assigned_domain must match engineer_name.")
    if not isinstance(domain_scope.get("in_scope_deliverables"), list) or not domain_scope["in_scope_deliverables"]:
        raise ValueError("domain_scope.in_scope_deliverables must be a non-empty list.")
    if not isinstance(domain_scope.get("out_of_scope_domains"), list):
        raise ValueError("domain_scope.out_of_scope_domains must be an explicit list.")
    if not isinstance(domain_scope.get("cross_domain_changes"), list) or domain_scope["cross_domain_changes"]:
        raise ValueError("Cross-domain changes are prohibited; route them to the owning Engineer.")
    if domain_scope.get("scope_violation") is not False:
        raise ValueError("domain_scope.scope_violation must explicitly be false.")
    report = {
        "task_id": task_id, "engineer": engineer_name, "status": normalized,
        "domain_scope": domain_scope,
        "completed_work": completed_work.strip(), "files_changed": files_changed or [],
        "self_test": {"outcome": self_test_outcome.strip().upper(),
                      "checks": self_test_checks or [], "evidence": self_test_evidence or []},
        "evidence": evidence or [], "issues": issues or [], "rationale": rationale.strip(),
        "reported_at": _now(), "reported_to": "Intelligent Agent",
    }
    task.setdefault("engineer_reports", {})[engineer_name] = report
    _save_session()
    return {"stored": True, "report": report,
            "report_destination": "Intelligent Brain via MCP; MCP retains raw evidence only."}


@mcp.tool()
def claim_task_file(task_id: str, file_path: str, engineer_name: str, purpose: str) -> dict[str, Any]:
    """Atomically claim one project-relative file for a single Engineer writer."""
    task = _task(task_id)
    if not _all_25_activations_valid(task):
        raise PermissionError("GLOBAL_ACTIVATION_GATE_REQUIRED: file claims are blocked until all 25 Engineers are activated.")
    if not _all_25_assessments_valid(task):
        raise PermissionError("GLOBAL_ASSESSMENT_GATE_REQUIRED: file claims are blocked until all 25 assessments pass.")
    own_assessment = None
    for item in task.get("activities", []):
        if item.get("stage") == "assessment" and item.get("actor") == engineer_name and item.get("status") == "PASS":
            try: own_assessment = json.loads(item.get("evidence", "{}"))
            except (TypeError, ValueError): own_assessment = None
    own_activation = any(item.get("stage") == "activation" and item.get("actor") == engineer_name
                         and item.get("status") == "PASS" and str(item.get("evidence", "")).strip()
                         for item in task.get("activities", []))
    if not own_activation:
        raise RuntimeError("ENGINEER_ACTIVATION_REQUIRED: acknowledge your role activation before claiming a project file.")
    if not isinstance(own_assessment, dict) or own_assessment.get("decision") != "APPLICABLE":
        raise PermissionError("Only an Engineer with its own valid APPLICABLE assessment may claim a project file.")
    if not isinstance(own_assessment.get("technical_plan"), list) or not own_assessment.get("technical_plan"):
        raise RuntimeError("ENGINEER_START_BLOCKED: submit your own non-empty technical_plan before claiming a file.")
    normalized_candidate = "/".join(part for part in file_path.replace("\\", "/").strip().split("/") if part not in {"", "."})
    activities = task.get("activities", [])
    latest_assessment_index = max(
        (index for index, item in enumerate(activities)
         if item.get("stage") == "assessment" and item.get("actor") == engineer_name),
        default=-1,
    )
    latest_clearance, latest_clearance_index, latest_clearance_status = None, -1, None
    for index, activity in enumerate(activities):
        if activity.get("stage") != "coordination" or activity.get("actor") != "Intelligent Brain":
            continue
        try:
            candidate = json.loads(activity.get("evidence", "{}"))
        except (TypeError, ValueError):
            continue
        if isinstance(candidate, dict) and candidate.get("engineer") == engineer_name:
            latest_clearance, latest_clearance_index = candidate, index
            latest_clearance_status = activity.get("status")
    clearance_found = (
        latest_clearance_index > latest_assessment_index
        and latest_clearance_status == "PASS"
        and isinstance(latest_clearance, dict)
        and latest_clearance.get("decision") == "READY_TO_START"
        and normalized_candidate in latest_clearance.get("approved_files", [])
        and isinstance(latest_clearance.get("execution_dependencies"), list)
    )
    if not clearance_found:
        raise PermissionError("EXECUTION_CLEARANCE_REQUIRED: Intelligent Brain must issue READY_TO_START clearance for this Engineer and exact file before it can be claimed.")
    if engineer_name not in ENGINEER_NAMES[:23]:
        raise ValueError("Only a Domain Engineer may claim a product file.")
    normalized = file_path.replace("\\", "/").strip()
    parts = [part for part in normalized.split("/") if part not in {"", "."}]
    if not normalized or normalized.startswith("/") or re.match(r"^[A-Za-z]:", normalized) or ".." in parts:
        raise ValueError("file_path must be a safe project-relative path.")
    if not purpose.strip():
        raise ValueError("purpose is required.")
    key = "/".join(parts)
    claims = task.setdefault("file_ownership", {})
    current = claims.get(key)
    if current and current.get("engineer") != engineer_name:
        return {"claimed": False, "file_path": key, "owner": current,
                "reason": "FILE_ALREADY_OWNED; do not modify this file concurrently."}
    claim = {"file_path": key, "engineer": engineer_name, "purpose": purpose.strip(),
             "claimed_at": _now(), "status": "ACTIVE"}
    claims[key] = claim
    _save_session()
    return {"claimed": True, "claim": claim}


@mcp.tool()
def release_task_file(task_id: str, file_path: str, engineer_name: str) -> dict[str, Any]:
    """Release a file claim after the Engineer has completed or abandoned its write."""
    task = _task(task_id)
    key = "/".join(part for part in file_path.replace("\\", "/").strip().split("/") if part not in {"", "."})
    claims = task.setdefault("file_ownership", {})
    current = claims.get(key)
    if not current:
        return {"released": False, "file_path": key, "reason": "NO_ACTIVE_CLAIM"}
    if current.get("engineer") != engineer_name:
        raise ValueError("Only the Engineer holding the file claim may release it.")
    del claims[key]
    _save_session()
    return {"released": True, "file_path": key, "released_by": engineer_name}


@mcp.tool()
def record_host_operation(
    task_id: str, operation: str, status: str, command_or_action: str,
    result_summary: str, evidence: str,
) -> dict[str, Any]:
    """Store evidence of an authorized host operation actually performed by the connected AI Agent."""
    task = _task(task_id)
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS"}:
        raise ValueError("Invalid host operation status.")
    if not all(value.strip() for value in (operation, command_or_action, result_summary, evidence)):
        raise ValueError("Operation, action, result summary and evidence are required.")
    record = {"actor": "Connected AI Agent", "coordinator": "Intelligent Brain",
              "operation": operation.strip(), "status": normalized,
              "command_or_action": command_or_action.strip(),
              "result_summary": result_summary.strip(), "evidence": evidence.strip(),
              "recorded_at": _now()}
    task.setdefault("host_operations", []).append(record)
    _save_session()
    return {"stored": True, "operation": record,
            "note": "MCP stores evidence only; Intelligent Brain owns diagnosis and next action."}


def _record_qa(task_id: str, qa_type: str, status: str, evidence: str, findings: list[dict[str, Any]] | None = None, reason: str = "", checks: list[str] | None = None) -> dict[str, Any]:
    """Store QA evidence without enforcing workflow policy in the MCP gateway."""
    task = _task(task_id)
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}:
        raise ValueError("QA status must be PASS, FAIL, BLOCKED, or NOT_APPLICABLE.")
    if not evidence.strip():
        raise ValueError("QA evidence is required.")
    item = {"role": "QA Automation Engineer" if qa_type == "automation" else "QA Testing Engineer", "status": normalized, "evidence": evidence.strip(), "checks": checks or [], "findings": findings or [], "reason": reason.strip(), "recorded_at": _now()}
    task["qa"][qa_type] = item
    _save_session()
    return {"task_id": task_id, "qa": item, "note": "Raw QA evidence stored; Intelligent Brain owns QA gates and repair decisions."}


@mcp.tool()
def record_automation_qa(task_id: str, status: str, evidence: str, findings: list[dict[str, Any]] | None = None, reason: str = "", checks: list[str] | None = None) -> dict[str, Any]:
    """Record the independent QA Automation Engineer result."""
    return _record_qa(task_id, "automation", status, evidence, findings, reason, checks)


@mcp.tool()
def record_manual_qa(task_id: str, status: str, evidence: str, findings: list[dict[str, Any]] | None = None, reason: str = "", checks: list[str] | None = None) -> dict[str, Any]:
    """Record the independent QA Testing Engineer result."""
    return _record_qa(task_id, "manual", status, evidence, findings, reason, checks)


@mcp.tool()
def get_workflow_status(task_id: str) -> dict[str, Any]:
    """Return raw task evidence; Intelligent Brain interprets workflow state."""
    task = _task(task_id)
    selected = task.get("selected_engineers", ENGINEER_NAMES)
    return {
        "task_id": task_id,
        "selected_engineers": selected,
        "activated_engineers": task.get("activated_engineers", selected),
        "engineer_assessments": task.get("engineer_assessments", []),
        "activated_engineer_count": len(task.get("activated_engineers", selected)),
        "activation_responses_required": len(task.get("activated_engineers", selected)),
        "engineers_assessed": len(task["engineer_assessments"]),
        "engineers_required": len(selected),
        "engineer_self_tests": task.get("engineer_self_tests", {}),
        "engineer_reports": task.get("engineer_reports", {}),
        "file_ownership": task.get("file_ownership", {}),
        "host_operations": task.get("host_operations", []),
        "activities": task["activities"],
        "qa": task["qa"],
        "note": "This endpoint returns stored evidence only; it does not decide readiness, QA completion, or task success.",
    }


# Register controlled workspace and host-execution capabilities.
from Runtime_tools import register_runtime_tools

register_runtime_tools(mcp, REPOSITORY_ROOT, RUNTIME_DIR / "permissions.json", SESSION_PATH)


if __name__ == "__main__":
    mcp.run(transport="stdio")
