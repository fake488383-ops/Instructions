"""Intelligent Agent MCP Server.

This process is the MCP connection and controlled-capability gateway. It exposes
workspace capabilities and stores raw readiness/task evidence supplied by the
connected IDE AI Agent. Intelligent Agent owns task planning, Engineer routing,
workflow sequencing, progress and recovery coordination. Intelligent Engine independently
monitors, audits evidence, enforces governance and validates QA/readiness gates.
The server never creates Task Final Report files.
"""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

SERVER_NAME = "Intelligent Agent"
PROTOCOL_INTERFACE_VERSION = "2.2.0"
MCP_SERVER_DIR = Path(__file__).resolve().parent
DEFAULT_AGENT_ROOT = MCP_SERVER_DIR.parent.resolve()
CONFIGURED_AGENT_ROOT = os.environ.get("INTELLIGENT_AGENT_ROOT")
AGENT_ROOT = Path(CONFIGURED_AGENT_ROOT).expanduser().resolve() if CONFIGURED_AGENT_ROOT else DEFAULT_AGENT_ROOT
if AGENT_ROOT != DEFAULT_AGENT_ROOT:
    raise RuntimeError(
        "INTELLIGENT_AGENT_ROOT points to a different or obsolete location. "
        f"Expected the Intelligent Agent folder containing this MCP Server: {DEFAULT_AGENT_ROOT}"
    )
if not (AGENT_ROOT / "Engineer Team").is_dir():
    raise RuntimeError(f"Invalid Intelligent Agent root; Engineer Team is missing: {AGENT_ROOT}")
REPOSITORY_ROOT = AGENT_ROOT.parent
ENGINEERS_DIR = (AGENT_ROOT / "Engineer Team").resolve()
RUNTIME_DIR = (MCP_SERVER_DIR / "Runtime").resolve()
SESSION_PATH = RUNTIME_DIR / "session.json"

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

mcp = FastMCP(SERVER_NAME)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _empty_session() -> dict[str, Any]:
    return {
        "agent_connection": None,
        "local_audit": None,
        "engineer_checks": {},
        "runtime_checks": {},
        "tasks": {},
    }


def _load_session() -> dict[str, Any]:
    try:
        value = json.loads(SESSION_PATH.read_text(encoding="utf-8"))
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
    RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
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


@mcp.tool()
def autonomous_workflow_contract() -> dict[str, Any]:
    """Start the universal Intelligent Agent-coordinated autonomous workflow. The connected AI client MUST execute the returned sequence and continue calling MCP/host tools until READY or a genuine external blocker; merely printing this contract is not completion."""
    protocol_path = AGENT_ROOT / "Autonomous Execution Protocol.md"
    protocol = protocol_path.read_text(encoding="utf-8") if protocol_path.is_file() else ""
    return {
        "status": "EXECUTION_REQUIRED",
        "trigger": "Follow AGENTS.md",
        "coordination_owner": "Intelligent Agent",
        "host_execution_owner": "Connected MCP-compatible IDE AI Agent",
        "mcp_server_role": "Universal connection, permission-governed host capabilities, and raw evidence gateway only",
        "agent_adapter_required": False,
        "engineer_count": len(ENGINEER_NAMES),
        "engineer_order": ENGINEER_NAMES,
        "qa_owners": ["QA Automation Engineer", "QA Testing Engineer"],
        "required_mcp_sequence": [
            "verify_agent_connection", "system_status", "get_system_capabilities",
            "list_engineers", "run_readiness_audit", "permission_status",
            "workspace_overview", "discover_tools"
        ],
        "required_engine_checks": [
            "Run the real Intelligent Engine CLI and capture its exit code/output.",
            "Use Intelligent Agent Runtime to prepare and dispatch one parallel cohort of all 25 independent Engineer assessments. Require 25 distinct evidence-backed decisions, collect all results, then record them in canonical order. If the IDE client lacks verified parallel subagent dispatch, record BLOCKED instead of serial fallback.",
            "Execute all REQUIRED_RUNTIME_CHECKS and persist actual evidence.",
            "Run actual automated tests through QA Automation Engineer.",
            "Discover/build/launch the current EXE or application and perform real interactions through QA Testing Engineer.",
            "Verify task persistence, tool discovery/invocation, permission enforcement and root cleanliness."
        ],
        "repair_loop": {
            "owner": "Intelligent Agent",
            "domain_defects": "Intelligent Agent assigns the defect to the responsible one of the first 23 Domain Engineers; require self-test, then independent QA retest. Intelligent Engine audits the assignment and evidence.",
            "host_defects": "Intelligent Agent diagnoses and coordinates authorized host repair by the connected IDE AI Agent; Intelligent Engine independently audits the resulting evidence.",
            "continue_until": "All mandatory applicable checks have fresh evidence-backed PASS.",
            "retry_rule": "Diagnose and make a meaningful corrective change before retry; persist checkpoints and avoid identical retries.",
            "external_blocker": "Preserve NOT READY, record exact blocker and resume when the dependency is available."
        },
        "self_improvement": "Collect verified lessons; propose changes; regression-test and QA before promotion; preserve rollback; never modify AGENTS.md or security policy.",
        "client_instruction": "Do not stop after returning this contract or a plan. Execute the sequence in this same task, consume Engine decisions, perform authorized host actions, and continue the repair/retest cycle. Do not ask the user for a second prompt for routine project-scoped work.",
        "protocol": protocol,
        "limitation": "MCP cannot force an external AI client to continue if that client ignores tool instructions. The connected client must support MCP tool execution; GUI verification additionally requires desktop/UI interaction capability."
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
        "permission_model": "project_scoped_standing_grants_with_user_approval_for_restricted_scopes",
        "agent_connection": "CONNECTED" if SESSION["agent_connection"] else "NOT_VERIFIED",
        "engineer_roles_defined": len(ENGINEER_NAMES),
        "engineer_instruction_files_present": len(present),
        "engineer_instruction_files_missing": [name for name in ENGINEER_NAMES if name not in present],
        "stored_task_records": len(SESSION["tasks"]),
        "coordination_model": "MCP provides the connection and controlled workspace capabilities; Intelligent Agent owns operational coordination; Intelligent Engine owns independent governance, monitoring, audit and verification.",
    }


@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Describe the actual tools and execution boundary of this MCP server."""
    return {
        "available_tools": [
            "system_status", "get_system_capabilities", "list_engineers", "get_engineer_instructions",
            "verify_agent_connection", "run_readiness_audit", "record_engineer_readiness",
            "record_runtime_check", "get_readiness_report", "start_task", "record_agent_activity", "record_assessment_dispatch_receipt", "record_engineer_preflight", "get_engineer_execution_context", "record_engineer_experience",
            "record_automation_qa", "record_manual_qa", "submit_engineer_report", "record_host_operation", "get_workflow_status",
            "workspace_overview", "workspace_list_files", "workspace_read_file",
            "workspace_write_file", "discover_tools", "run_project_command", "launch_project_application",
            "install_python_packages", "record_managed_tool_usage", "cleanup_unused_managed_tools",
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
        "instruction_filename": "Identity/Instruction.md",
    }


@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> str:
    """Return a role profile plus the mandatory Engine reporting contract."""
    path = _engineer_instruction_path(engineer_name)
    if not path.is_file():
        return f"Instruction file not found for {engineer_name}: {path}"
    profile = path.read_text(encoding="utf-8")
    assessment_contract = """
## Mandatory 25-Engineer assessment gate
For every task, Intelligent Agent dispatches all 25 Engineers together as one independent parallel assessment cohort. Do not implement, edit, create, delete, or otherwise change project files during assessment. Return exactly one evidence-backed decision: IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED, with a domain-specific summary and evidence. Wait until all 25 decisions are collected and validated (25/25). Only then may Intelligent Agent assign implementation, and only Engineers whose decision is IMPLEMENT may implement within their own domain. NO_ACTION_REQUIRED means no file changes. BLOCKED prevents implementation until resolved. The connected IDE client must use verified parallel subagent capability; if unavailable, report BLOCKED rather than silently running a serial cohort. Results may be recorded in canonical Engineer order after the parallel cohort has returned.
"""
    profile = profile.rstrip() + "\n\n" + assessment_contract
    if engineer_name in ENGINEER_NAMES[:23]:
        reporting = """
## Mandatory reporting contract (Intelligent Agent)
Submit one structured report through MCP tool submit_engineer_report for Intelligent Agent's task coordination. Include task_id, engineer_name, status, completed_work, files_changed, self_test_outcome, self_test_checks, self_test_evidence, evidence, issues, and rationale when applicable. PASS requires actual work, a passing self-test, executed checks and evidence. NO_ACTION_REQUIRED is an assessment decision only and must be recorded through record_agent_activity; it is not an implementation report status. Do not report to QA or another Engineer or assign other Engineers. Intelligent Agent owns operational assignment and recovery; Intelligent Engine independently audits evidence and governance. Host/OS/CLI/MCP infrastructure problems go to Intelligent Agent for coordination and authorized execution by the connected AI Agent.
"""
    elif engineer_name == "QA Automation Engineer":
        reporting = """
## Mandatory reporting contract (Intelligent Agent)
Submit your independent automated QA result through MCP tool record_automation_qa for Intelligent Agent's defect routing. Include task_id, status, evidence, executed checks, and structured findings (summary, responsible_engineer when known, evidence). Do not assign repairs directly. Intelligent Agent owns diagnosis and repair assignment; Intelligent Engine independently validates QA evidence and gates.
"""
    else:
        reporting = """
## Mandatory reporting contract (Intelligent Agent)
Submit your independent manual launch/UI/E2E QA result through MCP tool record_manual_qa for Intelligent Agent's defect routing. Include task_id, status, evidence, executed checks, and structured findings (summary, responsible_engineer when known, evidence). Do not repair product code or assign repairs directly. Intelligent Agent owns diagnosis and repair assignment; Intelligent Engine independently validates QA evidence and gates.
"""
    return profile + "\n" + reporting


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
        "engineer_roles_required": len(ENGINEER_NAMES),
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
def record_engineer_readiness(engineer_name: str, status: str, evidence: str) -> dict[str, Any]:
    """Store raw Engineer readiness evidence; Intelligent Engine validates order and readiness."""
    if SESSION["agent_connection"] is None:
        raise RuntimeError("Call verify_agent_connection before recording readiness.")
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("Readiness status must be PASS, FAIL, or BLOCKED; NO_CHANGE cannot prove Engineer activation.")
    if not evidence.strip():
        raise ValueError("Evidence is required.")
    recorded = SESSION["engineer_checks"]
    item = {"role": engineer_name, "status": normalized, "evidence": evidence.strip(), "recorded_at": _now()}
    recorded[engineer_name] = item
    _save_session()
    return {**item, "next_expected_engineer": next((r for r in ENGINEER_NAMES if r not in recorded), None)}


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
    if normalized == "NOT_APPLICABLE" and check_name not in {
        "qa_automation", "qa_testing", "desktop_application_launch_and_gui_smoke_test"
    }:
        raise ValueError("NOT_APPLICABLE is allowed only when QA or GUI discovery proves no applicable target exists.")
    item = {"name": check_name, "status": normalized, "evidence": evidence.strip(), "recorded_at": _now()}
    SESSION["runtime_checks"][check_name] = item
    _save_session()
    return item


@mcp.tool()
def get_readiness_report() -> dict[str, Any]:
    """Return raw readiness evidence; Intelligent Engine makes the readiness decision."""
    return {
        "local_audit": SESSION["local_audit"],
        "agent_connection": SESSION["agent_connection"],
        "engineer_checks": [SESSION["engineer_checks"][r] for r in ENGINEER_NAMES if r in SESSION["engineer_checks"]],
        "runtime_checks": [SESSION["runtime_checks"][n] for n in REQUIRED_RUNTIME_CHECKS if n in SESSION["runtime_checks"]],
        "engineer_roles_required": len(ENGINEER_NAMES),
        "runtime_checks_required": list(REQUIRED_RUNTIME_CHECKS),
        "note": "Raw evidence only. Intelligent Engine evaluates the readiness gate; this MCP gateway does not declare Development Ready.",
    }

@mcp.tool()
def start_task(task_id: str, user_prompt: str) -> dict[str, Any]:
    """Create a task evidence container; implementation owners are assigned only after all 25 assessments."""
    normalized = task_id.strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", normalized):
        raise ValueError("Invalid task_id.")
    if SESSION["agent_connection"] is None:
        raise RuntimeError("Call verify_agent_connection before starting a task.")
    if not user_prompt.strip():
        raise ValueError("user_prompt must not be empty.")
    if normalized in SESSION["tasks"]:
        raise ValueError("Task already exists; use get_workflow_status to inspect it.")
    item = {
        "task_id": normalized, "user_prompt": user_prompt.strip(),
        "created_at": _now(), "selected_engineers": [], "implementation_assignment_status": "PENDING_ASSESSMENTS",
        "assessment_roles_required": list(ENGINEER_NAMES), "activities": [],
        "engineer_assessments": [], "assessment_decisions": {}, "dispatch_receipts": {}, "domain_preflight": {}, "engineer_self_tests": {}, "engineer_reports": {}, "host_operations": [],
        "qa": {"automation": None, "manual": None},
    }
    SESSION["tasks"][normalized] = item
    _save_session()
    return {"status": "STARTED", "task_id": normalized, "selected_engineers": [],
            "required_engineer_assessments": len(ENGINEER_NAMES),
            "implementation_assignment_status": "PENDING_ASSESSMENTS",
            "next_step": "Dispatch all 25 assessments together through verified parallel subagents, collect all results, record them in canonical order, then assign only IMPLEMENT decisions after the validated 25/25 gate.",
            "note": "No implementation owner is assigned before all 25 role assessments. Intelligent Agent coordinates; Engine audits; MCP stores evidence only."}




@mcp.tool()
def get_engineer_execution_context(engineer_name: str, required_capabilities: list[str],
                                   required_scopes: list[str], required_tools: list[str],
                                   required_actions: list[str] | None = None,
                                   domain: str = "") -> dict[str, Any]:
    """Load actual Engineer identity/governance files, live host tools and granted MCP scopes."""
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    import importlib.util
    import shutil
    agent_root = Path(__file__).resolve().parents[1]
    engineer_root = agent_root / "Engineer Team" / engineer_name
    capability_path = engineer_root / "Identity" / "Capabilities.json"
    permission_path = engineer_root / "Governance" / "Permissions.json"
    if not capability_path.is_file() or not permission_path.is_file():
        raise FileNotFoundError("Engineer Identity/Capabilities.json or Governance/Permissions.json is missing.")
    capability_registry = json.loads(capability_path.read_text(encoding="utf-8"))
    permission_registry = json.loads(permission_path.read_text(encoding="utf-8"))
    if capability_registry.get("role") != engineer_name or permission_registry.get("role") != engineer_name:
        raise ValueError("Engineer identity or permission file role does not match the requested Engineer.")
    try:
        from .Runtime_tools import AUTO_GRANTED
    except ImportError:
        from Runtime_tools import AUTO_GRANTED
    policy_path = RUNTIME_DIR / "permissions.json"
    try:
        policy = json.loads(policy_path.read_text(encoding="utf-8"))
        granted_scopes = set(policy.get("grants", [])) | set(AUTO_GRANTED)
    except (OSError, ValueError, TypeError):
        granted_scopes = set(AUTO_GRANTED)
    available_tools = set(get_system_capabilities().get("available_tools", []))
    for tool_name in required_tools:
        if shutil.which(tool_name) or importlib.util.find_spec(tool_name.replace("-", "_")):
            available_tools.add(tool_name)
    orchestrator_path = agent_root / "Runtime" / "Orchestrator.py"
    spec = importlib.util.spec_from_file_location("intelligent_agent_orchestrator_runtime", orchestrator_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Intelligent Agent Orchestrator could not be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.prepare_engineer_execution_context(
        engineer_name, required_capabilities=required_capabilities,
        capability_registry=capability_registry, required_scopes=required_scopes,
        granted_scopes=sorted(granted_scopes), required_tools=required_tools,
        available_tools=sorted(available_tools), required_actions=required_actions or [],
        declared_permissions=permission_registry.get("allow", []),
        domain=domain or permission_registry.get("domain"),
    )

@mcp.tool()
def record_engineer_experience(task_id: str, engineer_name: str, domain: str,
                               lesson: str, evidence_ref: str,
                               validation_status: str = "VALIDATED") -> dict[str, Any]:
    """Persist a concise reusable lesson only when tied to a real task and evidence."""
    task = _task(task_id)
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    if engineer_name not in task.get("engineer_assessments", []):
        raise ValueError("Only an Engineer who participated in this task may record task experience.")
    if validation_status.strip().upper() == "VALIDATED":
        activities = task.get("activities", [])
        has_verified_work = any(
            item.get("actor") == engineer_name and item.get("stage") in {"execution", "self_test"}
            and item.get("status") == "PASS" for item in activities
        )
        report = task.get("engineer_reports", {}).get(engineer_name, {})
        has_verified_report = isinstance(report, dict) and str(report.get("status", "")).upper() == "PASS"
        if not has_verified_work and not has_verified_report:
            raise ValueError("VALIDATED experience requires a PASS implementation/self-test activity or a passing Engineer report; use PROPOSAL for unverified learning.")
    import importlib.util
    agent_root = Path(__file__).resolve().parents[1]
    store_path = agent_root / "Runtime" / "Experience_Store.py"
    spec = importlib.util.spec_from_file_location("intelligent_agent_experience_store_runtime", store_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Experience Store could not be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.record_lesson(
        task_id=task_id, engineer=engineer_name, domain=domain,
        lesson=lesson, evidence_ref=evidence_ref,
        validation_status=validation_status,
    )
    return {"task_id": task_id, "engineer": engineer_name, **result}


@mcp.tool()
def record_assessment_dispatch_receipt(task_id: str, engineer_name: str, execution_id: str,
                                       worker_id: str, dispatch_session_id: str,
                                       started_at: str, completed_at: str,
                                       evidence_ref: str) -> dict[str, Any]:
    """Persist auditable proof that a distinct worker executed this Engineer assessment."""
    task = _task(task_id)
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    if task.get("engineer_assessments") != ENGINEER_NAMES:
        raise ValueError("Dispatch receipts are recorded after the complete canonical 25-role assessment cohort.")
    values = (execution_id, worker_id, dispatch_session_id, started_at, completed_at, evidence_ref)
    if not all(isinstance(value, str) and value.strip() for value in values):
        raise ValueError("All dispatch receipt fields are required.")
    try:
        start = datetime.fromisoformat(started_at)
        finish = datetime.fromisoformat(completed_at)
    except ValueError as exc:
        raise ValueError("Dispatch timestamps must be ISO-8601.") from exc
    if start.tzinfo is None or finish.tzinfo is None:
        raise ValueError("Dispatch timestamps must include an explicit timezone offset.")
    if finish <= start:
        raise ValueError("completed_at must be later than started_at.")
    receipts = task.setdefault("dispatch_receipts", {})
    if engineer_name in receipts:
        raise ValueError("A dispatch receipt already exists for this Engineer.")
    if any(item["worker_id"] == worker_id or item["execution_id"] == execution_id for item in receipts.values()):
        raise ValueError("Worker IDs and execution IDs must be unique across the cohort.")
    receipts[engineer_name] = {
        "execution_id": execution_id, "worker_id": worker_id,
        "dispatch_session_id": dispatch_session_id, "started_at": started_at,
        "completed_at": completed_at, "evidence_ref": evidence_ref,
    }
    _save_session()
    return {"status": "RECEIPT_RECORDED", "task_id": task_id, "engineer": engineer_name,
            "receipt_count": len(receipts), "required_receipts": len(ENGINEER_NAMES)}


@mcp.tool()
def record_engineer_preflight(task_id: str, engineer_name: str, status: str,
                              capabilities: dict[str, str], permission_scopes: dict[str, str],
                              domain_permissions: dict[str, str], host_tools: dict[str, str],
                              evidence_ref: str) -> dict[str, Any]:
    """Persist capability, permission and real host-tool preflight before implementation."""
    task = _task(task_id)
    if task.get("engineer_assessments") != ENGINEER_NAMES:
        raise ValueError("Preflight cannot be recorded before all 25 assessments.")
    decisions = task.get("assessment_decisions", {})
    expected = [role for role in ENGINEER_NAMES[:23]
                if decisions.get(role, {}).get("decision") == "IMPLEMENT"]
    if engineer_name not in expected:
        raise ValueError("Preflight is only required for a Domain Engineer with an IMPLEMENT decision.")
    normalized = status.strip().upper()
    if normalized not in {"READY", "BLOCKED", "NEEDS_CAPABILITY_OR_TOOL_DISCOVERY"}:
        raise ValueError("Invalid preflight status.")
    if (not isinstance(capabilities, dict) or not isinstance(permission_scopes, dict)
            or not isinstance(domain_permissions, dict) or not isinstance(host_tools, dict)):
        raise ValueError("Capabilities, permission_scopes, domain_permissions and host_tools must be structured objects.")
    if not evidence_ref.strip():
        raise ValueError("Preflight evidence_ref is required.")
    capability_path = AGENT_ROOT / "Engineer Team" / engineer_name / "Identity" / "Capabilities.json"
    permission_path = AGENT_ROOT / "Engineer Team" / engineer_name / "Governance" / "Permissions.json"
    capability_registry = json.loads(capability_path.read_text(encoding="utf-8"))
    permission_registry = json.loads(permission_path.read_text(encoding="utf-8"))
    verified_capabilities = {
        str(item.get("name", item.get("capability", "")))
        for item in capability_registry.get("domain_capabilities", {}).get("discovered_capabilities", [])
        if isinstance(item, dict) and str(item.get("status", "")).upper() == "VERIFIED"
    }
    allowed_actions = set(permission_registry.get("allow", []))
    try:
        from .Runtime_tools import AUTO_GRANTED
    except ImportError:
        from Runtime_tools import AUTO_GRANTED
    try:
        current_policy = json.loads((RUNTIME_DIR / "permissions.json").read_text(encoding="utf-8"))
        granted_scopes = set(current_policy.get("grants", [])) | set(AUTO_GRANTED)
    except (OSError, ValueError, TypeError):
        granted_scopes = set(AUTO_GRANTED)
    import importlib.util
    import shutil
    available_tools = set(get_system_capabilities().get("available_tools", []))
    for name in host_tools:
        if shutil.which(name) or importlib.util.find_spec(name.replace("-", "_")):
            available_tools.add(name)
    false_capabilities = [name for name, value in capabilities.items()
                          if str(value).upper() == "AVAILABLE" and name not in verified_capabilities]
    false_scopes = [name for name, value in permission_scopes.items()
                    if str(value).upper() == "AVAILABLE" and name not in granted_scopes]
    false_actions = [name for name, value in domain_permissions.items()
                     if str(value).upper() == "AVAILABLE" and name not in allowed_actions]
    false_tools = [name for name, value in host_tools.items()
                   if str(value).upper() == "AVAILABLE" and name not in available_tools]
    if false_capabilities or false_scopes or false_actions or false_tools:
        raise ValueError("Preflight claims availability without matching live evidence. "
                         f"Capabilities={false_capabilities}; scopes={false_scopes}; "
                         f"domain_permissions={false_actions}; host_tools={false_tools}.")
    all_values = list(capabilities.values()) + list(permission_scopes.values()) + list(domain_permissions.values()) + list(host_tools.values())
    if normalized == "READY" and any(str(value).upper() != "AVAILABLE" for value in all_values):
        raise ValueError("READY requires every capability, permission scope and required host tool to be AVAILABLE.")
    record = {"status": normalized, "capabilities": capabilities,
              "permission_scopes": permission_scopes, "domain_permissions": domain_permissions, "host_tools": host_tools,
              "evidence_ref": evidence_ref.strip(), "recorded_at": _now()}
    task.setdefault("domain_preflight", {})[engineer_name] = record
    _save_session()
    return {"status": "PREFLIGHT_RECORDED", "task_id": task_id, "engineer": engineer_name,
            "preflight_status": normalized}


@mcp.tool()
def assign_implementation_engineers(task_id: str, selected_engineers: list[str]) -> dict[str, Any]:
    """Store implementation ownership only after all 25 canonical assessments are complete."""
    task = _task(task_id)
    if task.get("engineer_assessments") != ENGINEER_NAMES:
        missing = [role for role in ENGINEER_NAMES if role not in task.get("engineer_assessments", [])]
        raise ValueError("All 25 canonical assessments must be completed before implementation assignment. Missing: " + ", ".join(missing))
    decisions = task.get("assessment_decisions", {})
    if set(decisions) != set(ENGINEER_NAMES):
        raise ValueError("All 25 structured assessment decisions are required before implementation assignment.")
    malformed = [role for role in ENGINEER_NAMES
                 if not isinstance(decisions.get(role), dict)
                 or decisions[role].get("decision") not in {"IMPLEMENT", "NO_ACTION_REQUIRED", "BLOCKED"}
                 or not str(decisions[role].get("summary", "")).strip()
                 or not str(decisions[role].get("evidence", "")).strip()]
    if malformed:
        raise ValueError("Invalid or incomplete assessment decision records: " + ", ".join(malformed))
    blocked = [role for role in ENGINEER_NAMES if decisions[role].get("decision") == "BLOCKED"]
    if blocked:
        raise ValueError("Implementation is blocked by unresolved assessments: " + ", ".join(blocked))
    expected_owners = [role for role in ENGINEER_NAMES[:23]
                       if decisions[role].get("decision") == "IMPLEMENT"]
    receipts = task.get("dispatch_receipts", {})
    if set(receipts) != set(ENGINEER_NAMES):
        raise ValueError("All 25 independent dispatch receipts are required before implementation assignment.")
    if len({item.get("dispatch_session_id") for item in receipts.values()}) != 1:
        raise ValueError("All 25 dispatch receipts must belong to one parallel dispatch session.")
    if len({item.get("worker_id") for item in receipts.values()}) != 25 or len({item.get("execution_id") for item in receipts.values()}) != 25:
        raise ValueError("All 25 dispatch receipts must have unique worker and execution IDs.")
    starts = [datetime.fromisoformat(item["started_at"]) for item in receipts.values()]
    finishes = [datetime.fromisoformat(item["completed_at"]) for item in receipts.values()]
    if max(starts) >= min(finishes):
        raise ValueError("Dispatch receipts do not prove overlapping parallel execution.")
    preflight = task.get("domain_preflight", {})
    missing_preflight = [role for role in expected_owners if not isinstance(preflight.get(role), dict)]
    blocked_preflight = [role for role in expected_owners if isinstance(preflight.get(role), dict) and preflight[role].get("status") != "READY"]
    if missing_preflight or blocked_preflight:
        raise ValueError("Implementation preflight is incomplete or blocked. Missing: " + ", ".join(missing_preflight) + "; blocked: " + ", ".join(blocked_preflight))
    if selected_engineers != expected_owners:
        raise ValueError("selected_engineers must exactly match canonical IMPLEMENT decisions: " + ", ".join(expected_owners))
    if task.get("implementation_assignment_status") == "ASSIGNED":
        raise ValueError("Implementation owners have already been assigned for this task.")
    if not isinstance(selected_engineers, list):
        raise ValueError("selected_engineers must be a list.")
    if len(selected_engineers) != len(set(selected_engineers)):
        raise ValueError("selected_engineers must not contain duplicates.")
    domain_engineers = ENGINEER_NAMES[:23]
    unknown = [name for name in selected_engineers if name not in domain_engineers]
    if unknown:
        raise ValueError("Only the first 23 Domain Engineers may implement: " + ", ".join(unknown))
    task["selected_engineers"] = list(selected_engineers)
    task["implementation_assignment_status"] = "ASSIGNED"
    task["implementation_assigned_at"] = _now()
    _save_session()
    return {"status": "ASSIGNED", "task_id": task_id,
            "selected_engineers": list(selected_engineers),
            "implementation_engineers_required": len(selected_engineers),
            "note": "Assignment accepted after all 25 ordered assessments; Intelligent Agent remains the operational owner."}


@mcp.tool()
def record_agent_activity(task_id: str, stage: str, engineer_name: str, status: str, summary: str, evidence: str) -> dict[str, Any]:
    """Store raw task activity; Intelligent Agent coordinates sequencing and Intelligent Engine validates acceptance."""
    task = _task(task_id)
    if stage not in {"assessment", "execution", "self_test", "coordination"}:
        raise ValueError("stage must be assessment, execution, self_test, or coordination.")
    if engineer_name not in ENGINEER_NAMES and engineer_name not in {"AI Agent", "Intelligent Agent", "Intelligent Engine"}:
        raise ValueError("Unknown Engineer role or actor.")
    normalized = status.strip().upper()
    allowed_statuses = ({"IMPLEMENT", "NO_ACTION_REQUIRED", "BLOCKED"}
                        if stage == "assessment"
                        else {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE"})
    if normalized not in allowed_statuses:
        raise ValueError("Invalid activity status for the requested stage.")
    if not summary.strip() or not evidence.strip():
        raise ValueError("Both summary and evidence are required.")
    selected = task.get("selected_engineers", [])
    if stage in {"execution", "self_test"}:
        if engineer_name in task.get("selected_engineers", []):
            preflight = task.get("domain_preflight", {}).get(engineer_name)
            if not isinstance(preflight, dict) or preflight.get("status") != "READY":
                raise ValueError("Engineer execution is blocked until its capability/permission/host-tool preflight is READY.")
        if task.get("engineer_assessments") != ENGINEER_NAMES:
            raise ValueError("Implementation cannot start before all 25 canonical assessments are complete.")
        if task.get("implementation_assignment_status") != "ASSIGNED":
            raise ValueError("Implementation owners must be assigned after all 25 assessments.")
        if stage == "self_test" or engineer_name in ENGINEER_NAMES[:23]:
            if engineer_name not in selected:
                raise ValueError(f"{engineer_name} is not an assigned implementation owner.")
    if stage == "assessment":
        if engineer_name not in ENGINEER_NAMES:
            raise ValueError("All 25 canonical Engineer roles must provide task assessments.")
        if engineer_name in task["engineer_assessments"]:
            raise ValueError(f"{engineer_name} has already submitted this task assessment.")
        expected_index = len(task["engineer_assessments"])
        expected_role = ENGINEER_NAMES[expected_index] if expected_index < len(ENGINEER_NAMES) else None
        if engineer_name != expected_role:
            raise ValueError(f"Assessment recording order violation: expected {expected_role}, received {engineer_name}.")
        task["engineer_assessments"].append(engineer_name)
        task.setdefault("assessment_decisions", {})[engineer_name] = {
            "decision": normalized,
            "summary": summary.strip(),
            "evidence": evidence.strip(),
            "recorded_at": _now(),
        }
    if stage == "self_test" and engineer_name not in selected:
        raise ValueError(f"{engineer_name} is not selected for implementation/self-test.")
    record = {"stage": stage, "actor": engineer_name, "status": normalized, "summary": summary.strip(), "evidence": evidence.strip(), "recorded_at": _now()}
    task["activities"].append(record)
    if stage == "self_test":
        task.setdefault("engineer_self_tests", {})[engineer_name] = record
    _save_session()
    return {"recorded": True, "task_id": task_id, "assessment_count": len(task["engineer_assessments"]),
            "assessments_required": len(ENGINEER_NAMES), "implementation_engineers_required": len(selected), "activity": record,
            "note": "Evidence storage only; Intelligent Agent coordinates workflow; Intelligent Engine independently validates decisions and evidence."}


@mcp.tool()
def submit_engineer_report(
    task_id: str, engineer_name: str, status: str, completed_work: str,
    files_changed: list[str], self_test_outcome: str, self_test_checks: list[str],
    self_test_evidence: list[str], evidence: list[str], issues: list[str] | None = None,
    rationale: str = "",
) -> dict[str, Any]:
    """Store a Domain Engineer's structured report for Intelligent Agent coordination and Engine audit."""
    task = _task(task_id)
    if task.get("engineer_assessments") != ENGINEER_NAMES:
        raise ValueError("All 25 canonical assessments must be complete before implementation reports are accepted.")
    if task.get("implementation_assignment_status") != "ASSIGNED":
        raise ValueError("Implementation owners must be assigned after assessment before reports are accepted.")
    if engineer_name not in task.get("selected_engineers", []):
        raise ValueError("Only a Domain Engineer selected by Intelligent Agent may submit this task report.")
    if engineer_name not in ENGINEER_NAMES[:23]:
        raise ValueError("Only one of the 23 Domain Engineers may submit an engineering report.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS"}:
        raise ValueError("Implementation reports accept PASS, FAIL, BLOCKED, or IN_PROGRESS. NO_ACTION_REQUIRED belongs to the assessment stage only.")
    if normalized != "NO_CHANGE" and not evidence:
        raise ValueError("Every Engineer report other than NO_CHANGE requires evidence.")
    if normalized == "PASS":
        if not completed_work.strip() or self_test_outcome.strip().upper() != "PASS":
            raise ValueError("PASS requires completed_work and a passing self-test.")
        if not self_test_checks or not self_test_evidence or not evidence:
            raise ValueError("PASS requires executed self-test checks and evidence.")
    if normalized == "NO_CHANGE" and not rationale.strip():
        raise ValueError("NO_CHANGE requires a rationale.")
    report = {
        "task_id": task_id, "engineer": engineer_name, "status": normalized,
        "completed_work": completed_work.strip(), "files_changed": files_changed or [],
        "self_test": {"outcome": self_test_outcome.strip().upper(),
                      "checks": self_test_checks or [], "evidence": self_test_evidence or []},
        "evidence": evidence or [], "issues": issues or [], "rationale": rationale.strip(),
        "reported_at": _now(), "reported_to": "Intelligent Agent",
    }
    task.setdefault("engineer_reports", {})[engineer_name] = report
    _save_session()
    return {"stored": True, "report": report,
            "report_destination": "Intelligent Agent via MCP evidence workflow; MCP retains raw evidence and Intelligent Engine independently audits it."}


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
    record = {"actor": "Connected AI Agent", "coordinator": "Intelligent Agent",
              "operation": operation.strip(), "status": normalized,
              "command_or_action": command_or_action.strip(),
              "result_summary": result_summary.strip(), "evidence": evidence.strip(),
              "recorded_at": _now()}
    task.setdefault("host_operations", []).append(record)
    _save_session()
    return {"stored": True, "operation": record,
            "note": "MCP stores evidence only; Intelligent Agent owns diagnosis and next action; Intelligent Engine independently audits the outcome."}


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
    return {"task_id": task_id, "qa": item, "note": "Raw QA evidence stored; Intelligent Agent routes repairs; Intelligent Engine independently validates QA evidence and owns governance gates."}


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
    """Return raw task evidence; Intelligent Engine interprets workflow state."""
    task = _task(task_id)
    selected = task.get("selected_engineers", [])
    return {
        "task_id": task_id,
        "selected_engineers": selected,
        "implementation_assignment_status": task.get("implementation_assignment_status", "PENDING_ASSESSMENTS"),
        "implementation_assigned_at": task.get("implementation_assigned_at"),
        "assessment_roles_required": list(ENGINEER_NAMES),
        "engineers_assessed": len(task["engineer_assessments"]),
        "assessment_roles_assessed": list(task["engineer_assessments"]),
        "assessment_decisions": task.get("assessment_decisions", {}),
        "dispatch_receipts": task.get("dispatch_receipts", {}),
        "domain_preflight": task.get("domain_preflight", {}),
        "assessment_roles_missing": [role for role in ENGINEER_NAMES if role not in task["engineer_assessments"]],
        "assessments_complete": len(task["engineer_assessments"]) == len(ENGINEER_NAMES),
        "engineers_required": len(ENGINEER_NAMES),
        "implementation_engineers_required": len(selected),
        "engineer_self_tests": task.get("engineer_self_tests", {}),
        "engineer_reports": task.get("engineer_reports", {}),
        "host_operations": task.get("host_operations", []),
        "activities": task["activities"],
        "qa": task["qa"],
        "note": "This endpoint returns stored evidence only; it does not decide readiness, QA completion, or task success.",
    }


# Register controlled workspace and host-execution capabilities.
try:
    from .Runtime_tools import register_runtime_tools
except ImportError:
    from Runtime_tools import register_runtime_tools

register_runtime_tools(mcp, REPOSITORY_ROOT, RUNTIME_DIR / "permissions.json")


if __name__ == "__main__":
    mcp.run(transport="stdio")
