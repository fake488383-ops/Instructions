"""Intelligent Agent MCP Server.

This process is the MCP connection and controlled-capability gateway. It exposes
workspace capabilities, atomic task-file ownership claims and raw evidence supplied
by the connected IDE AI Agent. Intelligent Agent owns task orchestration and Engineer
activation; Intelligent Brain owns governance and evidence gates. The server never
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

from mcp.server.fastmcp import FastMCP

SERVER_NAME = "Intelligent Agent"
PROTOCOL_INTERFACE_VERSION = "2.1.0"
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
    "live_agent_verification_round_trip",
    "tool_discovery_and_invocation",
    "engineer_profile_discovery_and_routing",
    "engine_plan_generation_no_execution",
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
    """Start the Intelligent Agent-coordinated readiness workflow. The connected AI client MUST execute the verification sequence and continue until READY or a genuine external blocker; merely printing this contract is not completion."""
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
        "normal_task_activation_policy": "Activate all 25 roles; 23 Domain Engineers independently decide and execute only their own domain work, while 2 QA Engineers acknowledge activation and run independent final QA after implementation.",
        "engineer_order": ENGINEER_NAMES,
        "qa_owners": ["QA Automation Engineer", "QA Testing Engineer"],
        "required_mcp_sequence": [
            "verify_agent_connection", "system_status", "get_system_capabilities",
            "list_engineers", "get_engineer_instructions", "run_readiness_audit",
            "record_engineer_activation", "record_runtime_check", "get_readiness_report",
            "permission_status", "workspace_overview", "discover_tools",
            "tool_manager_cleanup_audit", "tool_manager_cleanup_plan", "install_python_packages"
        ],
        "normal_task_sequence": [
            "start_task with the full 23 Domain Engineer roster; the task record activates all 25 roles including QA",
            "Load and broadcast the same task brief to all 25 profiles through get_engineer_instructions",
            "Collect an initial activation acknowledgement from every role through record_agent_activity(stage=assessment)",
            "Each of the 23 Domain Engineers independently decides applicability, implements only its own domain work, self-tests, and submits PASS or NOT_APPLICABLE through submit_engineer_report",
            "Before each file write, claim_task_file; release_task_file after the write/test cycle",
            "After all Domain Engineer reports, collect independent QA evidence through record_automation_qa and record_manual_qa",
            "On a QA defect, Intelligent Agent reactivates only the responsible Engineer; collect repair report and QA retest evidence",
            "Call get_workflow_status; Intelligent Brain evaluates all-25 activation, 23 Engineer reports, QA gates and completion evidence"
        ],
        "required_engine_checks": [
            "Remain in READINESS_ONLY: generate a verification plan but create/execute no product development task and modify no product/application source code.",
            "Run the real Intelligent Brain CLI and capture its exit code/output.",
            "For initial readiness only, activate all 25 Engineers one by one for bounded role self-checks and record role-specific evidence; do not assign product implementation.",
            "Generate a verification plan only; do not create or execute a development task or modify product/application source code.",
            "Run a controlled framework-only fault injection, diagnose, repair and retest inside a disposable Intelligent Agent fixture.",
            "Verify Tool Manager required-tool discovery/install/invocation and cleanup audit.",
            "Execute all REQUIRED_RUNTIME_CHECKS and persist actual evidence.",
            "Run actual Intelligent Agent framework tests and read-only project inventory through QA Automation Engineer.",
            "QA Testing Engineer independently inspects and runs all discovered existing build targets and launches/interacts with runnable applications; if no runnable target exists, records evidence-backed NOT_APPLICABLE.",
            "Never modify product/application source code during readiness; repair only framework/runtime/verification infrastructure.",
            "Verify task persistence, tool discovery/invocation, permission enforcement and root cleanliness."
        ],
        "repair_loop": {
            "owner": "Intelligent Agent",
            "domain_defects": "During initial readiness, do not repair product/domain defects or modify product source. Only framework/runtime/verification defects may be repaired; product defects are reported for a later user-authorized development task.",
            "host_defects": "Intelligent Agent diagnoses and coordinates; connected IDE AI Agent performs authorized host operations; Intelligent Brain audits the evidence.",
            "continue_until": "All mandatory applicable checks have fresh evidence-backed PASS.",
            "retry_rule": "Diagnose and make a meaningful corrective change before retry; persist checkpoints and avoid identical retries.",
            "external_blocker": "Preserve NOT READY, record exact blocker and resume when the dependency is available."
        },
        "self_improvement": "Collect verified lessons; propose changes; regression-test and QA before promotion; preserve rollback; never modify AGENTS.md or security policy.",
        "client_instruction": "Do not stop after returning this contract or a plan. Execute the sequence in this same task, consume Intelligent Brain decisions, perform authorized host actions, and continue the repair/retest cycle. Do not ask the user for a second prompt for routine project-scoped work.",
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
    """Return a role profile plus the mandatory Intelligent Brain reporting contract."""
    path = _engineer_instruction_path(engineer_name)
    if not path.is_file():
        return f"Instruction file not found for {engineer_name}: {path}"
    profile = path.read_text(encoding="utf-8")
    if engineer_name in ENGINEER_NAMES[:23]:
        reporting = """
## Independent decide-and-do contract
You are activated with the same task brief as every other Domain Engineer. Independently inspect the task and relevant project context, decide whether your own domain has justified work, and immediately implement and self-test that work during this activation. Do not wait for a separate assessment phase or for Intelligent Agent to tell you what to implement. If no work in your domain is justified, submit NOT_APPLICABLE with a clear rationale. Never implement another Engineer’s specialist work. Do not modify a shared file while another Engineer owns an active write to it; coordinate through Intelligent Agent.

## Mandatory reporting contract (Intelligent Agent)
Submit one structured report only to Intelligent Agent through MCP tool submit_engineer_report. Include task_id, engineer_name, status, completed_work, files_changed, self_test_outcome, self_test_checks, self_test_evidence, evidence, and mandatory domain_scope with assigned_domain, non-empty in_scope_deliverables, out_of_scope_domains, empty cross_domain_changes, and scope_violation=false; include issues and rationale when applicable. PASS requires actual work, a passing self-test, executed checks and evidence. Use NOT_APPLICABLE (or legacy NO_CHANGE) only with a clear reason. Do not report to QA or another Engineer and do not assign other Engineers. Intelligent Agent coordinates task work and host/runtime recovery; Intelligent Brain independently audits evidence, permissions and readiness.
"""
    elif engineer_name == "QA Automation Engineer":
        reporting = """
## QA activation rule
You are activated with the full 25-Engineer task broadcast. Immediately acknowledge your task activation using MCP `record_agent_activity` with stage `assessment`, your exact Engineer name, status `PASS`, and evidence that your QA profile was loaded and QA scope was acknowledged. Do not implement product code. After Domain Engineer work is reported, perform independent final QA checks and report actual results. Do not perform another Engineer’s domain work.

## Mandatory reporting contract (Intelligent Agent)
Submit your independent automated QA result only to Intelligent Agent through MCP tool record_automation_qa. Include task_id, status, evidence, executed checks, and structured findings (summary, responsible_engineer when known, evidence). Do not assign repairs directly. Intelligent Agent owns diagnosis and repair assignment; Intelligent Brain audits the evidence.
"""
    else:
        reporting = """
## QA activation rule
You are activated with the full 25-Engineer task broadcast and acknowledge the task from your QA domain. Do not implement product code. After Domain Engineer work is reported, perform independent final QA checks and report actual results. Do not perform another Engineer’s domain work.

## Mandatory reporting contract (Intelligent Agent)
Submit your independent manual launch/UI/E2E QA result only to Intelligent Agent through MCP tool record_manual_qa. Include task_id, status, evidence, executed checks, and structured findings (summary, responsible_engineer when known, evidence). Do not repair product code or assign repairs directly. Intelligent Agent owns diagnosis and repair assignment; Intelligent Brain audits the evidence.
"""
    readiness_activation = """
## Initial Follow AGENTS.md activation — READINESS_ONLY
When this profile is loaded during initial readiness, activate only for a bounded self-check: confirm this role identity, read these instructions, inspect the role's declared capabilities and verify that the role can produce a meaningful response. Do not create a development task, implement features, or modify product/application source code. Return role-specific actions and evidence, including checks named `profile_read` and `role_response`, then record the result through MCP tool `record_engineer_activation`. Use `PASS` only when the profile was read and a real role-specific response was produced; otherwise use `FAIL` or `BLOCKED`. Intelligent Agent coordinates the sequence; Intelligent Brain audits the recorded evidence.
"""
    domain_boundary = """
## STRICT EXCLUSIVE DOMAIN OWNERSHIP — MANDATORY
You are autonomous ONLY inside your own role-defined specialist domain. Before acting, declare your assigned domain, in-scope deliverables, out-of-scope domains, an empty cross_domain_changes list, and scope_violation=false. Do not perform another Engineer's specialist analysis, design, implementation, optimization, approval or repair. Architecture Engineer alone owns system architecture; Performance Engineer alone owns profiling, benchmarking, bottleneck diagnosis and performance optimization; every other specialist discipline belongs to its correspondingly named Engineer. You may make routine local implementation choices and test your own deliverable, but this does not grant cross-domain ownership. If you discover an out-of-domain issue, record evidence and report it to Intelligent Agent for routing to the responsible Engineer; do not fix it yourself. Follow approved architecture. Cross-domain changes are a governance violation and must not be submitted as completed work.
"""
    return profile + "\n" + domain_boundary + "\n" + readiness_activation + "\n" + reporting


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
def record_engineer_activation(engineer_name: str, execution_id: str, activation: str,
                               actions: list[str], checks: list[dict[str, Any]],
                               status: str = "PASS") -> dict[str, Any]:
    """Record one Engineer's actual readiness-only activation and response; this is not a development assignment."""
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    if SESSION["agent_connection"] is None:
        raise RuntimeError("A live MCP connection must be verified first.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("status must be PASS, FAIL, or BLOCKED.")
    if (not execution_id.strip() or not activation.strip() or not isinstance(actions, list) or not actions
            or not all(isinstance(x, str) and x.strip() for x in actions)):
        raise ValueError("A unique execution_id, activation response and non-empty string actions are required.")
    if not isinstance(checks, list) or not checks:
        raise ValueError("Role-specific checks with evidence are required.")
    if any(not isinstance(x, dict) or not str(x.get("name", "")).strip()
           or x.get("result") not in {"PASS", "FAIL", "BLOCKED"}
           or not str(x.get("evidence", "")).strip() for x in checks):
        raise ValueError("Each check requires name, PASS/FAIL/BLOCKED result and inspectable evidence.")
    required = {"profile_read", "role_response"}
    if not required.issubset({x["name"] for x in checks if isinstance(x, dict)}):
        raise ValueError("Each Engineer activation must prove both profile_read and role_response.")
    item = {
        "status": normalized,
        "recorded_at": _now(),
        "evidence": json.dumps({
            "role": engineer_name, "result": normalized, "execution_id": execution_id.strip(),
            "activation": activation.strip(), "actions": actions, "checks": checks,
            "mode": "READINESS_ONLY", "development_work_performed": False
        }, ensure_ascii=False)
    }
    SESSION["engineer_checks"][engineer_name] = item
    _save_session()
    return {"engineer": engineer_name, "status": normalized, "recorded_at": item["recorded_at"],
            "mode": "READINESS_ONLY", "development_work_performed": False}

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
    item = {"name": check_name, "status": normalized, "evidence": evidence.strip(), "recorded_at": _now()}
    SESSION["runtime_checks"][check_name] = item
    _save_session()
    return item


@mcp.tool()
def get_readiness_report() -> dict[str, Any]:
    """Return raw readiness evidence; Intelligent Brain makes the readiness decision."""
    return {
        "local_audit": SESSION["local_audit"],
        "agent_connection": SESSION["agent_connection"],
        "runtime_checks": [SESSION["runtime_checks"][n] for n in REQUIRED_RUNTIME_CHECKS if n in SESSION["runtime_checks"]],
        "engineer_roles_required": len(ENGINEER_NAMES),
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
        raise ValueError("Every normal development task must activate all 23 Domain Engineers in canonical order; do not preselect relevant Engineers.")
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
    return {"status": "STARTED", "task_id": normalized, "selected_engineers": selected,
            "activated_domain_engineers": selected, "qa_engineers_for_final_verification": ENGINEER_NAMES[23:],
            "activated_engineer_count": len(ENGINEER_NAMES), "required_activation_responses": len(ENGINEER_NAMES), "required_engineer_reports": len(selected),
            "note": "All 23 Domain Engineers independently decide and execute justified in-domain work in the same task pass; irrelevant domains report NOT_APPLICABLE. QA Engineers acknowledge the broadcast, then perform independent final QA after implementation. MCP stores evidence only."}


@mcp.tool()
def record_agent_activity(task_id: str, stage: str, engineer_name: str, status: str, summary: str, evidence: str) -> dict[str, Any]:
    """Store raw task activity; Intelligent Agent orchestrates and Intelligent Brain audits evidence."""
    task = _task(task_id)
    if stage not in {"assessment", "execution", "self_test", "coordination"}:
        raise ValueError("stage must be assessment, execution, self_test, or coordination.")
    if engineer_name not in ENGINEER_NAMES and engineer_name not in {"AI Agent", "Intelligent Brain"}:
        raise ValueError("Unknown Engineer role or actor.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE", "NOT_APPLICABLE"}:
        raise ValueError("Invalid activity status.")
    if not summary.strip() or not evidence.strip():
        raise ValueError("Both summary and evidence are required.")
    selected = task.get("selected_engineers", ENGINEER_NAMES[:23])
    activated = task.get("activated_engineers", selected)
    if stage == "assessment" and engineer_name not in activated:
        raise ValueError(f"{engineer_name} is not activated for this task.")
    if stage == "self_test" and engineer_name not in selected:
        raise ValueError(f"{engineer_name} is not an implementation-domain Engineer for this task.")
    if stage == "assessment" and engineer_name not in task["engineer_assessments"]:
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
    if engineer_name not in task.get("selected_engineers", []):
        raise ValueError("Only an activated Domain Engineer may submit this task report.")
    if engineer_name not in ENGINEER_NAMES[:23]:
        raise ValueError("Only one of the 23 Domain Engineers may submit an engineering report.")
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
            "report_destination": "Intelligent Agent via MCP; MCP retains raw evidence only."}


@mcp.tool()
def claim_task_file(task_id: str, file_path: str, engineer_name: str, purpose: str) -> dict[str, Any]:
    """Atomically claim one project-relative file for a single Engineer writer."""
    task = _task(task_id)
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

register_runtime_tools(mcp, REPOSITORY_ROOT, RUNTIME_DIR / "permissions.json")


if __name__ == "__main__":
    mcp.run(transport="stdio")
