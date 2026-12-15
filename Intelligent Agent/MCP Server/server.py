"""Intelligent Agent MCP Server.

A standalone MCP communication and controlled-tool gateway used by Intelligent Engine
through a connected IDE AI Agent. The connected IDE AI Agent supplies reasoning
and performs authorized workspace execution; this server exposes Engineer
instructions, task evidence, QA gates and reporting tools.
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
PROTOCOL_INTERFACE_VERSION = "2.0.0"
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
REPORTS_DIR = RUNTIME_DIR / "reports"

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
    "live_agent_task_round_trip",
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
    return _safe_child(ENGINEERS_DIR, name, "instruction.md")


def _task(task_id: str) -> dict[str, Any]:
    normalized = task_id.strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", normalized):
        raise ValueError("task_id must contain only letters, numbers, dot, underscore, or hyphen.")
    task = SESSION["tasks"].get(normalized)
    if task is None:
        raise KeyError(f"Task not found: {normalized}")
    return task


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
        "active_tasks": sum(1 for task in SESSION["tasks"].values() if task.get("status") != "COMPLETED"),
        "coordination_model": "MCP exposes coordination and controlled workspace tools; connected IDE AI Agent provides reasoning and invokes tools.",
    }


@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Describe the actual tools and execution boundary of this MCP server."""
    return {
        "available_tools": [
            "system_status", "get_system_capabilities", "list_engineers", "get_engineer_instructions",
            "verify_agent_connection", "run_readiness_audit", "record_engineer_readiness",
            "record_runtime_check", "get_readiness_report", "start_task", "record_agent_activity",
            "record_automation_qa", "record_manual_qa", "get_workflow_status",
            "generate_task_final_report", "workspace_overview", "workspace_list_files", "workspace_read_file",
            "workspace_write_file", "discover_tools", "run_project_command",
            "permission_status", "request_permission",
        ],
        "engineer_count": len(ENGINEER_NAMES),
        "qa_roles": ["QA Automation Engineer", "QA Testing Engineer"],
        "execution_boundary": (
            "The MCP server is a universal tool and permission gateway. Compatible MCP clients connect directly; "
            "no per-agent adapter is required. The connected AI Agent provides reasoning. Missing permissions "
            "use pre-authorized project scopes; other missing scopes create explicit user approval requests. The server never grants access beyond its declared policy."
        ),
        "coordination_owner": "Intelligent Engine",
        "reasoning_and_host_execution_owner": "Connected IDE AI Agent",
        "server_role": "MCP communication, tool discovery, permission-gated workspace access, and evidence recording.",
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
        "instruction_filename": "instruction.md",
    }


@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> str:
    """Return the actual instruction.md for one of the 25 Engineer roles."""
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
    """Record an evidence-backed readiness assessment in canonical Engineer order."""
    if SESSION["agent_connection"] is None:
        raise RuntimeError("Call verify_agent_connection before recording readiness.")
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError("Unknown Engineer role.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "NO_CHANGE"}:
        raise ValueError("status must be PASS, FAIL, BLOCKED, or NO_CHANGE.")
    if not evidence.strip():
        raise ValueError("Evidence is required.")
    recorded = SESSION["engineer_checks"]
    next_role = next((role for role in ENGINEER_NAMES if role not in recorded), None)
    if engineer_name != next_role and engineer_name not in recorded:
        raise ValueError(f"Canonical order violation. Expected: {next_role}; received: {engineer_name}.")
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
    if normalized == "NOT_APPLICABLE" and check_name != "desktop_application_launch_and_gui_smoke_test":
        raise ValueError("NOT_APPLICABLE is allowed only for the desktop GUI check.")
    item = {"name": check_name, "status": normalized, "evidence": evidence.strip(), "recorded_at": _now()}
    SESSION["runtime_checks"][check_name] = item
    _save_session()
    return item


@mcp.tool()
def get_readiness_report() -> dict[str, Any]:
    """Return evidence-based readiness without treating missing execution as PASS."""
    audit = SESSION["local_audit"]
    engineers = SESSION["engineer_checks"]
    runtime = SESSION["runtime_checks"]
    passed_engineers = [r for r in ENGINEER_NAMES if engineers.get(r, {}).get("status") in {"PASS", "NO_CHANGE"}]
    missing_engineers = [r for r in ENGINEER_NAMES if engineers.get(r, {}).get("status") not in {"PASS", "NO_CHANGE"}]
    passed_runtime = [n for n in REQUIRED_RUNTIME_CHECKS if runtime.get(n, {}).get("status") in {"PASS", "NOT_APPLICABLE"}]
    missing_runtime = [n for n in REQUIRED_RUNTIME_CHECKS if n not in passed_runtime]
    ready = bool(audit and audit.get("status") == "PASS" and SESSION["agent_connection"] and len(passed_engineers) == len(ENGINEER_NAMES) and not missing_runtime)
    return {
        "status": "READY_FOR_DEVELOPMENT" if ready else "VERIFICATION_INCOMPLETE",
        "development_ready": ready,
        "local_audit_status": audit.get("status", "NOT_RUN") if audit else "NOT_RUN",
        "ide_agent_mcp_connection": "PASS" if SESSION["agent_connection"] else "NOT_VERIFIED",
        "engineers": {"required": len(ENGINEER_NAMES), "passed": len(passed_engineers), "missing_or_failed": missing_engineers,
                      "records": [engineers[r] for r in ENGINEER_NAMES if r in engineers]},
        "runtime_checks": {"required": len(REQUIRED_RUNTIME_CHECKS), "passed": len(passed_runtime),
                           "missing_or_failed": missing_runtime, "records": [runtime[n] for n in REQUIRED_RUNTIME_CHECKS if n in runtime]},
        "note": "Only actual evidence counts. This report does not prove host permissions, execution, or GUI behavior unless recorded with evidence.",
    }


@mcp.tool()
def start_task(task_id: str, user_prompt: str) -> dict[str, Any]:
    """Create a durable task record for the connected AI Agent's execution workflow."""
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
        "task_id": normalized, "user_prompt": user_prompt.strip(), "status": "IN_PROGRESS",
        "created_at": _now(), "activities": [], "engineer_assessments": [],
        "qa": {"automation": None, "manual": None},
    }
    SESSION["tasks"][normalized] = item
    _save_session()
    return {"status": "STARTED", "task_id": normalized, "required_engineer_assessments": len(ENGINEER_NAMES)}


@mcp.tool()
def record_agent_activity(task_id: str, stage: str, engineer_name: str, status: str, summary: str, evidence: str) -> dict[str, Any]:
    """Record an Engineer assessment or execution activity for a task."""
    task = _task(task_id)
    if stage not in {"assessment", "execution", "coordination"}:
        raise ValueError("stage must be assessment, execution, or coordination.")
    if engineer_name not in ENGINEER_NAMES and engineer_name != "AI Agent":
        raise ValueError("Unknown Engineer role or actor.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE"}:
        raise ValueError("Invalid activity status.")
    if not summary.strip() or not evidence.strip():
        raise ValueError("Both summary and evidence are required.")
    if stage == "assessment":
        next_role = next((r for r in ENGINEER_NAMES if r not in task["engineer_assessments"]), None)
        if engineer_name not in task["engineer_assessments"] and engineer_name != next_role:
            raise ValueError(f"Assessment order violation. Expected: {next_role}.")
        task["engineer_assessments"] = [r for r in task["engineer_assessments"] if r != engineer_name] + [engineer_name]
    record = {"stage": stage, "actor": engineer_name, "status": normalized, "summary": summary.strip(), "evidence": evidence.strip(), "recorded_at": _now()}
    task["activities"].append(record)
    _save_session()
    return {"recorded": True, "task_id": task_id, "assessment_count": len(task["engineer_assessments"]), "activity": record}


def _record_qa(task_id: str, qa_type: str, status: str, evidence: str) -> dict[str, Any]:
    task = _task(task_id)
    if len(task["engineer_assessments"]) != len(ENGINEER_NAMES):
        raise RuntimeError("Complete all 25 Engineer assessments before recording QA results.")
    normalized = status.strip().upper()
    if normalized not in {"PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}:
        raise ValueError("QA status must be PASS, FAIL, BLOCKED, or NOT_APPLICABLE.")
    if not evidence.strip():
        raise ValueError("QA evidence is required.")
    item = {"role": "QA Automation Engineer" if qa_type == "automation" else "QA Testing Engineer", "status": normalized, "evidence": evidence.strip(), "recorded_at": _now()}
    task["qa"][qa_type] = item
    _save_session()
    return {"task_id": task_id, "qa": item}


@mcp.tool()
def record_automation_qa(task_id: str, status: str, evidence: str) -> dict[str, Any]:
    """Record the independent QA Automation Engineer result."""
    return _record_qa(task_id, "automation", status, evidence)


@mcp.tool()
def record_manual_qa(task_id: str, status: str, evidence: str) -> dict[str, Any]:
    """Record the independent QA Testing Engineer result."""
    return _record_qa(task_id, "manual", status, evidence)


@mcp.tool()
def get_workflow_status(task_id: str) -> dict[str, Any]:
    """Return task progress, all Engineer assessments, activity and QA evidence."""
    task = _task(task_id)
    assessed = len(task["engineer_assessments"])
    qa = task["qa"]
    qa_complete = all(qa[k] is not None and qa[k]["status"] in {"PASS", "NOT_APPLICABLE"} for k in ("automation", "manual"))
    if any(qa[k] is not None and qa[k]["status"] in {"FAIL", "BLOCKED"} for k in ("automation", "manual")):
        status = "QA_FAILED_OR_BLOCKED"
    elif assessed == len(ENGINEER_NAMES) and qa_complete:
        status = "READY_FOR_FINAL_REPORT"
    elif assessed < len(ENGINEER_NAMES):
        status = "ENGINEER_ASSESSMENT_IN_PROGRESS"
    else:
        status = "QA_PENDING"
    task["status"] = status
    _save_session()
    return {"task_id": task_id, "status": status, "engineers_assessed": assessed, "engineers_required": len(ENGINEER_NAMES),
            "activities": task["activities"], "qa": qa}


@mcp.tool()
def generate_task_final_report(task_id: str, report_data: dict[str, Any]) -> dict[str, Any]:
    """Render and persist the Task Final Report under MCP Server/runtime/reports."""
    task = _task(task_id)
    if not isinstance(report_data, dict):
        raise TypeError("report_data must be an object.")
    required = ("completion", "before_after", "engineer_summary", "testing_summary", "execution_summary", "problem_solution", "suggestions")
    missing = [key for key in required if key not in report_data]
    if missing:
        raise ValueError("Missing report sections: " + ", ".join(missing))
    rows = []
    for key in required:
        value = report_data[key]
        rendered = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
        escaped = rendered.replace("|", "\\|").replace("\n", "<br>")
        rows.append(f"| {key.replace('_', ' ').title()} | {escaped} |")
    markdown = "\n".join([
        f"# Task Final Report — {task_id}", "", f"Generated: {_now()}", "",
        "| Section | Verified details |", "|---|---|", *rows, "",
        "## Recorded workflow evidence", "",
        f"- Engineer assessments: {len(task['engineer_assessments'])}/{len(ENGINEER_NAMES)}",
        f"- Activity records: {len(task['activities'])}",
        f"- QA Automation: {task['qa']['automation'] or 'Pending'}",
        f"- QA Testing: {task['qa']['manual'] or 'Pending'}", "",
        "Only supplied evidence is included. Missing or unverified outcomes must remain Pending/Blocked.",
    ]) + "\n"
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    report_path = _safe_child(REPORTS_DIR, f"{task_id}.md")
    report_path.write_text(markdown, encoding="utf-8")
    task["report_path"] = str(report_path)
    task["report_generated_at"] = _now()
    qa_complete = all(task["qa"][key] is not None and task["qa"][key]["status"] in {"PASS", "NOT_APPLICABLE"} for key in ("automation", "manual"))
    task["status"] = "COMPLETED" if len(task["engineer_assessments"]) == len(ENGINEER_NAMES) and qa_complete else "REPORT_GENERATED_INCOMPLETE"
    _save_session()
    return {"status": "GENERATED", "task_id": task_id, "report_path": str(report_path), "report": markdown}


# Register controlled workspace and host-execution capabilities.
from runtime_tools import register_runtime_tools

register_runtime_tools(mcp, REPOSITORY_ROOT, RUNTIME_DIR / "permissions.json")


if __name__ == "__main__":
    mcp.run(transport="stdio")
