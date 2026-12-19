"""Intelligent Agent MCP Server.

This process is the MCP connection and controlled-capability gateway. It exposes
workspace capabilities and stores raw readiness/task evidence supplied by the
connected IDE AI Agent. Intelligent Agent owns task planning, Engineer routing,
workflow sequencing, progress and recovery coordination. Monitor independently
audits evidence, enforces governance and validates QA/readiness gates.
The server never creates Task Final Report files.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
import threading
from functools import wraps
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
    "monitor_startup",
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
_SESSION_LOCK = threading.RLock()


def _session_serialized(function):
    """Serialize each state-changing MCP call within the single server process."""
    @wraps(function)
    def wrapped(*args, **kwargs):
        with _SESSION_LOCK:
            return function(*args, **kwargs)
    return wrapped


def _save_session() -> None:
    RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n",
            prefix=".session.", suffix=".tmp", dir=RUNTIME_DIR, delete=False,
        ) as handle:
            temporary_name = handle.name
            json.dump(SESSION, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, SESSION_PATH)
    finally:
        if temporary_name and os.path.exists(temporary_name):
            os.unlink(temporary_name)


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
    protocol_path = AGENT_ROOT / "Execution Engine" / "Autonomous Execution Protocol.md"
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
        "engine_readiness_entrypoint": {
            "file": "Intelligent Agent/Monitor/Runtime/Engine.py",
            "argument": "Follow AGENTS.md",
            "expected_mode": "READINESS_ONLY",
            "instruction": "Execute this CLI entry point through the connected host and consume its complete execution_directive and recovery_contract in the same task."
        },
        "native_subagent_dispatch": {
            "client": "Kilo Code",
            "tool": "task",
            "built_in_subagent_type": "general",
            "required_arguments": ["subagent_type", "description", "prompt"],
            "background_argument": True,
            "dispatch_rule": "Prepare one task call per Engineer using subagent_type='general'; put the Engineer role and its Identity/Instruction.md path in the prompt. Do not use the Engineer role name as subagent_type unless that custom Kilo subagent is actually configured and listed by the host.",
            "batch_rule": "Issue all 25 task calls together in one assistant message. Wait for all 25 results before recording readiness evidence.",
            "schema_failure_rule": "If the host rejects a task call, inspect its live tool schema, correct the missing/invalid required argument, and retry only the affected unstarted Engineer. Never resend the same malformed payload repeatedly."
        },
        "required_engine_checks": [
            "Run the real Monitor CLI and capture its exit code/output.",
            "Run the Monitor entry point with the exact readiness trigger: the connected host executes its configured Python interpreter on Intelligent Agent/Monitor/Runtime/Engine.py with the argument 'Follow AGENTS.md'. Consume the returned READINESS_ONLY execution_directive; do not stop after printing it.",
            Intelligent Agent directly prepares 25 role-specific assessment prompts and dispatches them through the connected IDE's actual task tool. For Kilo Code, every task call MUST include subagent_type='general', a role-specific description, a role-specific prompt containing that Engineer's Identity/Instruction.md path, and background=true; issue all 25 calls together in one assistant message. Engineer role names belong in the prompt, not in subagent_type unless an identically named custom Kilo subagent is confirmed configured. If the host rejects arguments, inspect the live schema and repair only the failed calls instead of repeating malformed calls. Collect 25 distinct actual reports before recording them in canonical order. A separate capability-probe or provider-attestation API is not a prerequisite. Preserve each actual role response, unique execution ID and evidence reference. Native task results may omit worker IDs, shared session IDs and timestamps; do not require or fabricate them. If the host supplies genuine dispatch metadata, retain it as optional client-reported evidence. If the host has no task/subagent tool, record BLOCKED rather than serializing.",
            "Execute all REQUIRED_RUNTIME_CHECKS and persist actual evidence.",
            "Run actual automated tests through QA Automation Engineer.",
            "Discover/build/launch the current EXE or application and perform real interactions through QA Testing Engineer.",
            "Verify task persistence, tool discovery/invocation, permission enforcement and root cleanliness."
        ],
        "repair_loop": {
            "owner": "Intelligent Agent",
            "domain_defects": "Intelligent Agent assigns the defect to the responsible one of the first 23 Domain Engineers; require self-test, then independent QA retest. Monitor audits the assignment and evidence.",
            "host_defects": "Intelligent Agent diagnoses and coordinates authorized host repair by the connected IDE AI Agent; Monitor independently audits the resulting evidence.",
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
@_session_serialized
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
        "coordination_model": "MCP provides the connection and controlled workspace capabilities; Intelligent Agent owns operational coordination; Monitor owns independent governance, monitoring, audit and verification.",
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
For every task, Intelligent Agent dispatches all 25 Engineers together as one independent parallel assessment cohort. Do not implement, edit, create, delete, or otherwise change project files during assessment. Return exactly one evidence-backed decision: IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED, with a domain-specific summary and evidence. Wait until all 25 decisions are collected and validated (25/25). Only then may Intelligent Agent assign implementation, and only Engineers whose decision is IMPLEMENT may implement within their own domain. NO_ACTION_REQUIRED means no file changes. BLOCKED prevents implementation until resolved. The connected IDE client must dispatch actual independent parallel subagents. For Kilo Code, use its task tool with required subagent_type='general', a role-specific description, a prompt containing this Engineer's Identity/Instruction.md path, and background=true; launch all 25 calls together in one assistant message. The Engineer role is prompt context, not the subagent_type, unless a matching custom subagent is confirmed configured. If a call is rejected, inspect the live task schema and correct the missing/invalid argument before retrying only that unstarted role; do not repeat malformed payloads. A separate capability-probe or provider-attestation API is not required; actual distinct role-specific responses, unique execution IDs and inspectable evidence are validated after dispatch. Standardized worker/session/timestamp receipts are optional host metadata, not a gate. If native parallel dispatch is genuinely unavailable, report BLOCKED rather than silently running a serial cohort. Results may be recorded in canonical Engineer order after the parallel cohort has returned.
"""
    profile = profile.rstrip() + "\n\n" + assessment_contract
    if engineer_name in ENGINEER_NAMES[:23]:
        reporting = """
## Mandatory reporting contract (Intelligent Agent)
Submit one structured report through MCP tool submit_engineer_report for Intelligent Agent's task coordination. Include task_id, engineer_name, status, completed_work, files_changed, self_test_outcome, self_test_checks, self_test_evidence, evidence, issues, and rationale when applicable. PASS requires actual work, a passing self-test, executed checks and evidence. NO_ACTION_REQUIRED is an assessment decision only and must be recorded through record_agent_activity; it is not an implementation report status. Do not report to QA or another Engineer or assign other Engineers. Intelligent Agent owns operational assignment and recovery; Monitor independently audits evidence and governance. Host/OS/CLI/MCP infrastructure problems go to Intelligent Agent for coordination and authorized execution by the connected AI Agent.
"""
    elif engineer_name == "QA Automation Engineer":
        reporting = """
## Mandatory reporting contract (Intelligent Agent)
Submit your independent automated QA result through MCP tool record_automation_qa for Intelligent Agent's defect routing. Include task_id, status, evidence, executed checks, and structured findings (summary, responsible_engineer when known, evidence). Do not assign repairs directly. Intelligent Agent owns diagnosis and repair assignment; Monitor independently validates QA evidence and gates.
"""
    else:
        reporting = """
## Mandatory reporting contract (Intelligent Agent)
Submit your independent manual launch/UI/E2E QA result through MCP tool record_manual_qa for Intelligent Agent's defect routing. Include task_id, status, evidence, executed checks, and structured findings (summary, responsible_engineer when known, evidence). Do not repair product code or assign repairs directly. Intelligent Agent owns diagnosis and repair assignment; Monitor independently validates QA evidence and gates.
"""
    return profile + "\n" + reporting


@mcp.tool()
@_session_serialized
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
@_session_serialized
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
@_session_serialized
def record_engineer_readiness(engineer_name: str, status: str, evidence: str) -> dict[str, Any]:
    """Store raw Engineer readiness evidence; Monitor validates order and readiness."""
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
@_session_serialized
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
@_session_serialized
def get_readiness_report() -> dict[str, Any]:
    """Return raw readiness evidence; Monitor makes the readiness decision."""
    return {
        "local_audit": SESSION["local_audit"],
        "agent_connection": SESSION["agent_connection"],
        "engineer_checks": [SESSION["engineer_checks"][r] for r in ENGINEER_NAMES if r in SESSION["engineer_checks"]],
        "runtime_checks": [SESSION["runtime_checks"][n] for n in REQUIRED_RUNTIME_CHECKS if n in SESSION["runtime_checks"]],
        "engineer_roles_required": len(ENGINEER_NAMES),
        "runtime_checks_required": list(REQUIRED_RUNTIME_CHECKS),
        "note": "Raw evidence only. Monitor evaluates the readiness gate; this MCP gateway does not declare Development Ready.",
    }

@mcp.tool()
@_session_serialized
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
    if not all(isinstance(items, list) and items for items in
               (required_capabilities, required_scopes, required_tools, required_actions or [])):
        raise ValueError("Preflight requires explicit non-empty task-derived capabilities, scopes, tools, and domain actions; empty requirements cannot produce READY.")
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
    # Intelligent Agent performs the task-specific preflight directly; no separate Orchestrator module.
    discovered = capability_registry.get("domain_capabilities", {}).get("discovered_capabilities", [])
    verified = {
        str(item.get("name", item.get("capability", "")))
        for item in discovered
        if isinstance(item, dict) and str(item.get("status", "")).upper() == "VERIFIED"
    }
    declared_categories = capability_registry.get("domain_capabilities", {}).get("starter_capability_categories", {})
    declared = set()
    if isinstance(declared_categories, dict):
        declared.update(str(name) for name in declared_categories)
        for values in declared_categories.values():
            if isinstance(values, list):
                declared.update(str(name) for name in values)
    elif isinstance(declared_categories, list):
        declared.update(str(name) for name in declared_categories)
    capabilities = {
        name: "AVAILABLE" if name in verified else "UNVERIFIED" if name in declared else "MISSING"
        for name in required_capabilities
    }
    scopes = {name: "AVAILABLE" if name in granted_scopes else "BLOCKED" for name in required_scopes}
    tools = {name: "AVAILABLE" if name in available_tools else "MISSING" for name in required_tools}
    actions = required_actions or []
    declared_permissions = permission_registry.get("allow", [])
    domain_permissions = {
        name: "AVAILABLE" if name in declared_permissions else "BLOCKED"
        for name in actions
    }
    blocked = any(value == "BLOCKED" for value in scopes.values()) or any(
        value == "BLOCKED" for value in domain_permissions.values()
    )
    missing = any(value != "AVAILABLE" for value in tools.values()) or any(
        value in {"MISSING", "UNVERIFIED"} for value in capabilities.values()
    )
    preflight = {
        "status": "BLOCKED" if blocked else "NEEDS_CAPABILITY_OR_TOOL_DISCOVERY" if missing else "READY",
        "capabilities": capabilities,
        "permission_scopes": scopes,
        "domain_permissions": domain_permissions,
        "host_tools": tools,
        "policy": "Capability declarations do not prove tool installation and never grant permission.",
    }
    required_manifest = {
        "capabilities": list(required_capabilities),
        "permission_scopes": list(required_scopes),
        "domain_permissions": list(actions),
        "host_tools": list(required_tools),
    }
    if any(not values or len(values) != len(set(values)) for values in required_manifest.values()):
        raise ValueError("Every Engineer preflight category needs a non-empty, duplicate-free task-derived requirement list.")
    store_path = agent_root / "Execution Engine" / "Experience_Store.py"
    store_spec = importlib.util.spec_from_file_location("intelligent_agent_experience_store_runtime", store_path)
    if store_spec is None or store_spec.loader is None:
        raise RuntimeError("Experience Store could not be loaded.")
    store_module = importlib.util.module_from_spec(store_spec)
    store_spec.loader.exec_module(store_module)
    lessons = store_module.retrieve_lessons(engineer_name, domain=domain or permission_registry.get("domain"))
    return {
        "engineer": engineer_name,
        "validated_lessons": lessons,
        "experience_store_status": "LOADED",
        "preflight": preflight,
        "required_manifest": required_manifest,
        "execution_allowed": preflight["status"] == "READY",
    }

@mcp.tool()
@_session_serialized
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
    store_path = agent_root / "Execution Engine" / "Experience_Store.py"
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
@_session_serialized
def record_assessment_dispatch_receipt(task_id: str, engineer_name: str, execution_id: str,
                                       worker_id: str, dispatch_session_id: str,
                                       started_at: str, completed_at: str,
                                       evidence_ref: str) -> dict[str, Any]:
    """Store caller-supplied dispatch metadata as UNVERIFIED evidence, never as proof."""
    task = _task(task_id)
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    values = (execution_id, worker_id, dispatch_session_id, started_at, completed_at, evidence_ref)
    if not all(isinstance(value, str) and value.strip() for value in values):
        raise ValueError("All dispatch receipt fields are required.")
    try:
        start = datetime.fromisoformat(started_at)
        finish = datetime.fromisoformat(completed_at)
    except ValueError as exc:
        raise ValueError("Dispatch timestamps must be ISO-8601.") from exc
    if start.tzinfo is None or finish.tzinfo is None or finish <= start:
        raise ValueError("Dispatch timestamps must have timezone offsets and a positive interval.")
    receipts = task.setdefault("dispatch_receipts", {})
    if engineer_name in receipts:
        raise ValueError("A dispatch receipt already exists for this Engineer.")
    if any(item.get("worker_id") == worker_id or item.get("execution_id") == execution_id
           for item in receipts.values()):
        raise ValueError("Worker IDs and execution IDs must be unique across the cohort.")
    receipts[engineer_name] = {
        "execution_id": execution_id, "worker_id": worker_id,
        "dispatch_session_id": dispatch_session_id, "started_at": started_at,
        "completed_at": completed_at, "evidence_ref": evidence_ref,
        "verification_status": "UNVERIFIED",
        "verification_reason": "MCP caller-supplied fields are not an IDE/provider attestation.",
    }
    _save_session()
    return {"status": "UNVERIFIED_RECEIPT_RECORDED", "task_id": task_id,
            "engineer": engineer_name, "receipt_count": len(receipts),
            "required_receipts": len(ENGINEER_NAMES),
            "implementation_gate": "Intelligent Agent Execution Engine and Monitor validate all 25 actual role-specific assessment responses, unique execution IDs and evidence. This optional receipt is retained only when the host genuinely supplies the metadata; provenance remains client-reported unless a trusted verifier is available."}


@mcp.tool()
@_session_serialized
def record_engineer_preflight(task_id: str, engineer_name: str, status: str,
                              capabilities: dict[str, str], permission_scopes: dict[str, str],
                              domain_permissions: dict[str, str], host_tools: dict[str, str],
                              evidence_ref: str,
                              required_manifest: dict[str, list[str]] | None = None) -> dict[str, Any]:
    """Persist capability, permission and real host-tool preflight before implementation."""
    task = _task(task_id)
    if engineer_name not in ENGINEER_NAMES[:23]:
        raise ValueError("Preflight evidence is only applicable to one of the first 23 Domain Engineers.")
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
    all_groups = {
        "capabilities": capabilities,
        "permission_scopes": permission_scopes,
        "domain_permissions": domain_permissions,
        "host_tools": host_tools,
    }
    if normalized == "READY":
        if not isinstance(required_manifest, dict) or set(required_manifest) != set(all_groups):
            raise ValueError("READY requires the complete task-derived required_manifest for all four preflight categories.")
        for category, evidence_map in all_groups.items():
            required = required_manifest.get(category)
            if (not isinstance(required, list) or not required
                    or not all(isinstance(value, str) and value.strip() for value in required)
                    or len(required) != len(set(required))
                    or set(evidence_map) != set(required)):
                raise ValueError(f"READY {category} evidence keys must exactly match its non-empty immutable task requirement manifest.")
    all_values = list(capabilities.values()) + list(permission_scopes.values()) + list(domain_permissions.values()) + list(host_tools.values())
    if normalized == "READY" and any(str(value).upper() != "AVAILABLE" for value in all_values):
        raise ValueError("READY requires every capability, permission scope and required host tool to be AVAILABLE.")
    preflight_records = task.setdefault("domain_preflight", {})
    existing_record = preflight_records.get(engineer_name)
    normalized_manifest = required_manifest or {}
    if isinstance(existing_record, dict) and existing_record.get("required_manifest") != normalized_manifest:
        raise ValueError("A task's Engineer preflight requirement manifest is immutable once recorded.")
    record = {"status": normalized, "capabilities": capabilities,
              "permission_scopes": permission_scopes, "domain_permissions": domain_permissions, "host_tools": host_tools,
              "required_manifest": normalized_manifest,
              "evidence_ref": evidence_ref.strip(), "recorded_at": _now()}
    preflight_records[engineer_name] = record
    _save_session()
    return {"status": "PREFLIGHT_RECORDED", "task_id": task_id, "engineer": engineer_name,
            "preflight_status": normalized}


@mcp.tool()
@_session_serialized
def assign_implementation_engineers(task_id: str, selected_engineers: list[str]) -> dict[str, Any]:
    """Store Intelligent Agent's proposed ownership as an unverified request only."""
    task = _task(task_id)
    if not isinstance(selected_engineers, list) or len(selected_engineers) != len(set(selected_engineers)):
        raise ValueError("selected_engineers must be a duplicate-free list.")
    if any(role not in ENGINEER_NAMES[:23] for role in selected_engineers):
        raise ValueError("Only the first 23 Domain Engineers may be proposed as implementation owners.")
    task["requested_implementation_engineers"] = list(selected_engineers)
    task["implementation_assignment_status"] = "SUBMITTED_UNVERIFIED"
    task["assignment_submitted_at"] = _now()
    _save_session()
    return {
        "status": "SUBMITTED_UNVERIFIED", "task_id": task_id,
        "requested_implementation_engineers": list(selected_engineers),
        "note": "MCP stores the Intelligent Agent's ownership request only. Monitor independently validates the 25/25 cohort, actual role-specific subagent responses with unique execution IDs (provider verification is optional), preflight and exact IMPLEMENT decisions before execution is permitted."
    }


@mcp.tool()
@_session_serialized
def record_agent_activity(task_id: str, stage: str, engineer_name: str, status: str, summary: str, evidence: str) -> dict[str, Any]:
    """Store raw activity evidence; sequencing and acceptance belong outside MCP."""
    task = _task(task_id)
    if stage not in {"assessment", "execution", "self_test", "coordination"}:
        raise ValueError("stage must be assessment, execution, self_test, or coordination.")
    if engineer_name not in ENGINEER_NAMES and engineer_name not in {"AI Agent", "Intelligent Agent", "Monitor"}:
        raise ValueError("Unknown Engineer role or actor.")
    normalized = status.strip().upper()
    allowed_statuses = ({"IMPLEMENT", "NO_ACTION_REQUIRED", "BLOCKED"}
                        if stage == "assessment"
                        else {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE"})
    if normalized not in allowed_statuses:
        raise ValueError("Invalid activity status for the requested stage.")
    if not summary.strip() or not evidence.strip():
        raise ValueError("Both summary and evidence are required.")
    if stage == "assessment":
        decisions = task.setdefault("assessment_decisions", {})
        if engineer_name in decisions:
            raise ValueError(f"{engineer_name} has already submitted this task assessment.")
        decisions[engineer_name] = {
            "decision": normalized, "summary": summary.strip(),
            "evidence": evidence.strip(), "recorded_at": _now(),
        }
        if engineer_name not in task.setdefault("engineer_assessments", []):
            task["engineer_assessments"].append(engineer_name)
    record = {
        "stage": stage, "actor": engineer_name, "status": normalized,
        "summary": summary.strip(), "evidence": evidence.strip(), "recorded_at": _now(),
    }
    task.setdefault("activities", []).append(record)
    if stage == "self_test":
        task.setdefault("engineer_self_tests", {})[engineer_name] = record
    _save_session()
    return {
        "recorded": True, "task_id": task_id,
        "assessment_count": len(task.get("assessment_decisions", {})),
        "assessments_required": len(ENGINEER_NAMES),
        "requested_implementation_engineers": len(task.get("requested_implementation_engineers", [])),
        "activity": record,
        "note": "Passive evidence storage only; Intelligent Agent owns sequencing and Monitor independently validates every gate."
    }


@mcp.tool()
@_session_serialized
def submit_engineer_report(
    task_id: str, engineer_name: str, status: str, completed_work: str,
    files_changed: list[str], self_test_outcome: str, self_test_checks: list[str],
    self_test_evidence: list[str], evidence: list[str], issues: list[str] | None = None,
    rationale: str = "",
) -> dict[str, Any]:
    """Store a Domain Engineer's structured report for Intelligent Agent coordination and Engine audit."""
    task = _task(task_id)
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
            "report_destination": "Intelligent Agent via MCP evidence workflow; MCP retains raw evidence and Monitor independently audits it."}


@mcp.tool()
@_session_serialized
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
            "note": "MCP stores evidence only; Intelligent Agent owns diagnosis and next action; Monitor independently audits the outcome."}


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
    return {"task_id": task_id, "qa": item, "note": "Raw QA evidence stored; Intelligent Agent routes repairs; Monitor independently validates QA evidence and owns governance gates."}


@mcp.tool()
@_session_serialized
def record_automation_qa(task_id: str, status: str, evidence: str, findings: list[dict[str, Any]] | None = None, reason: str = "", checks: list[str] | None = None) -> dict[str, Any]:
    """Record the independent QA Automation Engineer result."""
    return _record_qa(task_id, "automation", status, evidence, findings, reason, checks)


@mcp.tool()
@_session_serialized
def record_manual_qa(task_id: str, status: str, evidence: str, findings: list[dict[str, Any]] | None = None, reason: str = "", checks: list[str] | None = None) -> dict[str, Any]:
    """Record the independent QA Testing Engineer result."""
    return _record_qa(task_id, "manual", status, evidence, findings, reason, checks)


@mcp.tool()
@_session_serialized
def get_workflow_status(task_id: str) -> dict[str, Any]:
    """Return raw task evidence; Monitor interprets workflow state."""
    task = _task(task_id)
    selected = task.get("selected_engineers", [])
    requested = task.get("requested_implementation_engineers", [])
    return {
        "task_id": task_id,
        "selected_engineers": selected,
        "requested_implementation_engineers": requested,
        "implementation_assignment_status": task.get("implementation_assignment_status", "PENDING_ASSESSMENTS"),
        "implementation_assigned_at": task.get("implementation_assigned_at"),
        "assignment_submitted_at": task.get("assignment_submitted_at"),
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
        "implementation_engineers_requested": len(requested),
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
