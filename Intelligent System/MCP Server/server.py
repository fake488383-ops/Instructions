"""Intelligent System MCP Server.

The server exposes read-only project discovery plus evidence-recording tools
for the first-run readiness audit. It does not silently start product development.
"""
from __future__ import annotations

import importlib
import json
import os
import sys
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

SERVER_NAME = "Intelligent System"
PROTOCOL_INTERFACE_VERSION = "1.1.0"
MCP_SERVER_DIR = Path(__file__).resolve().parent
SYSTEM_ROOT = Path(
    os.environ.get("INTELLIGENT_SYSTEM_ROOT", str(MCP_SERVER_DIR.parent))
).expanduser().resolve()
REPOSITORY_ROOT = SYSTEM_ROOT.parent
ENGINEERS_DIR = SYSTEM_ROOT / "Engineer Team"

ENGINEER_NAMES = [
    "Architecture Engineer",
    "UI-UX Engineer",
    "AI-ML Engineer",
    "Backend Engineer",
    "Blockchain Engineer",
    "Cross-Platform Engineer",
    "Database Engineer",
    "DevOps Engineer",
    "Digital Twin Engineer",
    "Frontend Engineer",
    "Geospatial Systems Engineer",
    "Governance Engineer",
    "Knowledge Engineer",
    "Networking Engineer",
    "Observability Engineer",
    "Performance Engineer",
    "Privacy Engineer",
    "Quantum Computing Engineer",
    "Release Engineer",
    "Reliability Engineer",
    "Robotics Engineer",
    "Security Engineer",
    "Sustaining Engineer",
    "QA Automation Engineer",
    "QA Testing Engineer"
]

REQUIRED_RUNTIME_CHECKS = (
    "engine_gateway_binding",
    "assessment_sequence_25",
    "execution_dispatch",
    "execution_evidence_validation",
    "qa_automation",
    "qa_testing",
    "monitoring_event_tracking",
    "recovery_and_retry",
    "governance_approval_gate",
    "knowledge_and_improvement",
    "tool_manager_install_update_verification",
    "gateway_health_and_reconnect",
    "mcp_disconnect_recovery",
    "task_state_recovery_after_restart",
    "qa_failure_repair_and_retest",
    "host_permission_enforcement",
    "project_root_cleanliness_and_path_containment",
    "desktop_application_launch_and_gui_smoke_test",
)

mcp = FastMCP(SERVER_NAME)
SESSION_PATH = MCP_SERVER_DIR / "runtime" / "readiness-session.json"


def _load_readiness_session() -> dict[str, Any]:
    empty = {
        "agent_connection": None,
        "local_audit": None,
        "engineer_checks": {},
        "runtime_checks": {},
    }
    try:
        data = json.loads(SESSION_PATH.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return empty
        for key, default in empty.items():
            if key not in data:
                data[key] = default
            elif key == "local_audit":
                if data[key] is not None and not isinstance(data[key], dict):
                    data[key] = None
            elif not isinstance(data[key], type(default)):
                data[key] = default
        # A persisted PASS is not proof that this process still has a live MCP client.
        data["agent_connection"] = None
        return data
    except (OSError, ValueError, TypeError):
        return empty


def _save_readiness_session() -> None:
    SESSION_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary = SESSION_PATH.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(READINESS_SESSION, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary, SESSION_PATH)


READINESS_SESSION: dict[str, Any] = _load_readiness_session()


def _safe_engineer_readme(engineer_name: str) -> Path:
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError(f"Unknown Engineer role: {engineer_name}")
    candidate = (ENGINEERS_DIR / engineer_name / "README.md").resolve()
    if not candidate.is_relative_to(ENGINEERS_DIR.resolve()):
        raise ValueError("Resolved path is outside the Engineer Team directory.")
    return candidate


def _run_local_audit(run_unit_tests: bool = True) -> dict[str, Any]:
    root_string = str(REPOSITORY_ROOT)
    if root_string not in sys.path:
        sys.path.insert(0, root_string)
    audit_module = importlib.import_module(
        "Intelligent System.Intelligent Engine.Readiness.audit"
    )
    result = audit_module.run_readiness_audit(
        SYSTEM_ROOT,
        run_tests=run_unit_tests,
    )
    READINESS_SESSION["local_audit"] = result
    _save_readiness_session()
    return result


@mcp.tool()
def system_status() -> dict[str, Any]:
    """Return MCP server and Engine implementation status."""
    return {
        "server": SERVER_NAME,
        "interface_version": PROTOCOL_INTERFACE_VERSION,
        "transport": "stdio",
        "status": "MCP_SERVER_READY",
        "engine_status": "GATEWAY_NOT_BOUND",
        "agent_connection": "CONNECTED" if READINESS_SESSION["agent_connection"] else "NOT_VERIFIED",
        "development_readiness": "READY_FOR_DEVELOPMENT" if get_readiness_report()["development_ready"] else "VERIFICATION_INCOMPLETE",
        "readiness_audit_available": True,
        "engineer_team_count": len(ENGINEER_NAMES),
        "engineer_team_directory_exists": ENGINEERS_DIR.is_dir(),
        "message": (
            "The Engine implementation exists. Live execution still requires "
            "a compatible AI Agent host to bind a real AgentGateway and pass the readiness checks."
        ),
    }


@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Describe the capabilities currently exposed by this MCP server."""
    return {
        "available": [
            "system_status",
            "get_system_capabilities",
            "list_engineers",
            "get_engineer_instructions",
            "verify_agent_connection",
            "run_readiness_audit",
            "record_engineer_readiness",
            "record_runtime_check",
            "get_readiness_report",
            "generate_task_final_report",
        ],
        "not_yet_automated_inside_engine": [
            "host_agent_gateway_binding_and_task_execution",
            "automatic_mcp_process_supervision_and_restart",
            "host_specific_desktop_ui_testing",
        ],
        "connection_model": (
            "Compatible AI Agents may connect through this MCP stdio server or a host-provided CLI/API/SDK adapter. "
            "A successful verify_agent_connection call proves only the live MCP round trip; task execution still requires a bound AgentGateway."
        ),
    }


@mcp.tool()
def list_engineers() -> dict[str, Any]:
    """List the fixed 25-role Engineer Team in canonical order."""
    existing = [
        name for name in ENGINEER_NAMES
        if (ENGINEERS_DIR / name / "README.md").is_file()
    ]
    missing = [name for name in ENGINEER_NAMES if name not in existing]
    return {
        "total": len(ENGINEER_NAMES),
        "engineers": ENGINEER_NAMES,
        "profiles_present": existing,
        "profiles_missing": missing,
    }


@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> str:
    """Read an Engineer role's README from the repository."""
    try:
        readme = _safe_engineer_readme(engineer_name)
    except ValueError as exc:
        return str(exc)
    if not readme.is_file():
        return f"Instructions file not found for {engineer_name}."
    return readme.read_text(encoding="utf-8")


@mcp.tool()
def verify_agent_connection(client_name: str) -> dict[str, Any]:
    """Record a live connection after the IDE agent successfully invokes this MCP tool."""
    name = client_name.strip()
    if not name:
        raise ValueError("client_name must not be empty.")
    result = {
        "status": "PASS",
        "client_name": name,
        "server": SERVER_NAME,
        "interface_version": PROTOCOL_INTERFACE_VERSION,
        "proof": "This response was returned to a live MCP tool invocation.",
    }
    READINESS_SESSION["agent_connection"] = result
    _save_readiness_session()
    return result


@mcp.tool()
def run_readiness_audit(run_unit_tests: bool = True) -> dict[str, Any]:
    """Run local repository, Engine structure, configuration, and unit-test checks."""
    return _run_local_audit(run_unit_tests)


@mcp.tool()
def record_engineer_readiness(
    engineer_name: str,
    status: str,
    evidence: str,
) -> dict[str, Any]:
    """Record one Engineer's live self-check, enforcing the canonical 25-role order."""
    if READINESS_SESSION["agent_connection"] is None:
        raise RuntimeError("Verify the IDE Agent MCP connection before recording Engineer checks.")
    normalized_status = status.strip().upper()
    if normalized_status not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("status must be PASS, FAIL, or BLOCKED.")
    if not evidence.strip():
        raise ValueError("Evidence is required; unsupported PASS claims are not accepted.")
    completed = [
        role for role in ENGINEER_NAMES
        if READINESS_SESSION["engineer_checks"].get(role, {}).get("status") == "PASS"
    ]
    expected_index = len(completed)
    if expected_index >= len(ENGINEER_NAMES):
        raise RuntimeError("All 25 Engineer readiness checks are already recorded as PASS.")
    expected_role = ENGINEER_NAMES[expected_index]
    if engineer_name != expected_role:
        raise ValueError(f"Engineer order violation. Expected: {expected_role}; received: {engineer_name}.")
    record = {"role": engineer_name, "status": normalized_status, "evidence": evidence.strip()}
    READINESS_SESSION["engineer_checks"][engineer_name] = record
    _save_readiness_session()
    return {
        **record,
        "next_expected_engineer": engineer_name if normalized_status in {"FAIL", "BLOCKED"}
        else (ENGINEER_NAMES[expected_index + 1] if expected_index + 1 < len(ENGINEER_NAMES) else None),
        "message": "Fix and retest this Engineer before proceeding." if normalized_status == "FAIL"
        else "Engineer readiness evidence recorded.",
    }


@mcp.tool()
def record_runtime_check(check_name: str, status: str, evidence: str) -> dict[str, Any]:
    """Record evidence for a required Engine integration/runtime check."""
    if READINESS_SESSION["agent_connection"] is None:
        raise RuntimeError("Verify the IDE Agent MCP connection before recording runtime checks.")
    if check_name not in REQUIRED_RUNTIME_CHECKS:
        raise ValueError("Unknown check. Allowed checks: " + ", ".join(REQUIRED_RUNTIME_CHECKS))
    normalized_status = status.strip().upper()
    if normalized_status not in {"PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}:
        raise ValueError("status must be PASS, FAIL, BLOCKED, or NOT_APPLICABLE.")
    if not evidence.strip():
        raise ValueError("Evidence is required; unsupported PASS/NOT_APPLICABLE claims are not accepted.")
    if normalized_status == "NOT_APPLICABLE" and check_name != "desktop_application_launch_and_gui_smoke_test":
        raise ValueError("NOT_APPLICABLE is permitted only for the desktop application check.")
    record = {"name": check_name, "status": normalized_status, "evidence": evidence.strip()}
    READINESS_SESSION["runtime_checks"][check_name] = record
    _save_readiness_session()
    return record


@mcp.tool()
def get_readiness_report() -> dict[str, Any]:
    """Return the current first-run readiness evidence and development gate state."""
    local_audit = READINESS_SESSION["local_audit"]
    local_status = local_audit["status"] if local_audit else "NOT_RUN"
    engineer_checks = READINESS_SESSION["engineer_checks"]
    passed_engineers = [
        role for role in ENGINEER_NAMES
        if engineer_checks.get(role, {}).get("status") == "PASS"
    ]
    runtime_checks = READINESS_SESSION["runtime_checks"]
    passed_runtime = [
        name for name in REQUIRED_RUNTIME_CHECKS
        if runtime_checks.get(name, {}).get("status") in {"PASS", "NOT_APPLICABLE"}
    ]
    missing_engineers = [role for role in ENGINEER_NAMES if role not in passed_engineers]
    missing_runtime = [name for name in REQUIRED_RUNTIME_CHECKS if name not in passed_runtime]
    agent_status = "PASS" if READINESS_SESSION["agent_connection"] else "NOT_VERIFIED"
    development_ready = (
        local_status == "PASS"
        and agent_status == "PASS"
        and len(passed_engineers) == len(ENGINEER_NAMES)
        and len(passed_runtime) == len(REQUIRED_RUNTIME_CHECKS)
    )
    return {
        "status": "READY_FOR_DEVELOPMENT" if development_ready else "VERIFICATION_INCOMPLETE",
        "development_ready": development_ready,
        "local_audit_status": local_status,
        "ide_agent_mcp_connection": agent_status,
        "engineers": {
            "required": len(ENGINEER_NAMES),
            "passed": len(passed_engineers),
            "missing_or_failed": missing_engineers,
            "records": [engineer_checks[role] for role in ENGINEER_NAMES if role in engineer_checks],
        },
        "runtime_checks": {
            "required": len(REQUIRED_RUNTIME_CHECKS),
            "passed": len(passed_runtime),
            "missing_or_failed": missing_runtime,
            "records": [runtime_checks[name] for name in REQUIRED_RUNTIME_CHECKS if name in runtime_checks],
        },
        "local_audit": local_audit,
        "note": (
            "A readiness PASS requires actual evidence for every gate. This report does not "
            "claim that unrecorded desktop, external service, or live gateway behavior passed."
        ),
    }



@mcp.tool()
def generate_task_final_report(task_id: str, report_data: dict[str, Any]) -> dict[str, Any]:
    """Render and persist the canonical Task Final Report before an Agent stops a task."""
    import re

    normalized_task_id = task_id.strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", normalized_task_id):
        raise ValueError("task_id must contain only letters, numbers, dot, underscore, or hyphen.")
    if not isinstance(report_data, dict):
        raise TypeError("report_data must be an object containing evidence for every report section.")

    required_sections = (
        "before_after", "engineer_summary", "testing_summary",
        "execution_summary", "problem_solution", "suggestions", "completion",
    )
    missing = [key for key in required_sections if key not in report_data]
    if missing:
        raise ValueError("Missing report sections: " + ", ".join(missing))

    reporting_module = importlib.import_module(
        "Intelligent System.Intelligent Engine.Reporting.final_report"
    )
    markdown = reporting_module.render_task_final_report(normalized_task_id, report_data)
    report_dir = SYSTEM_ROOT / "Intelligent Engine" / "Runtime" / "Reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / f"{normalized_task_id}.md"
    report_path.write_text(markdown, encoding="utf-8")
    return {
        "status": "GENERATED",
        "task_id": normalized_task_id,
        "report_path": str(report_path),
        "report": markdown,
        "evidence_policy": "Only supplied evidence is rendered; absent measurements are shown as N/A or Pending.",
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
