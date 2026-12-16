"""Evidence-based initial readiness evaluation owned by Intelligent Engine."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from config import MCP_SERVER_ROOT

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

    passed_runtime = []
    missing_runtime = []
    for name in REQUIRED_RUNTIME_CHECKS:
        item = runtime_checks.get(name)
        status = item.get("status") if isinstance(item, dict) else None
        evidence = str(item.get("evidence", "")).strip() if isinstance(item, dict) else ""
        valid = handshake_at is not None and status == "PASS" and bool(evidence) and _recorded_at_or_after(item, "recorded_at", handshake_at)
        if name in {"qa_automation", "qa_testing"} and valid:
            try:
                details = json.loads(evidence)
            except (TypeError, ValueError):
                details = {}
            if name == "qa_automation":
                commands = details.get("commands") if isinstance(details, dict) else None
                valid = isinstance(commands, list) and bool(commands) and all(
                    isinstance(command, dict) and str(command.get("command", "")).strip()
                    and str(command.get("working_directory", "")).strip()
                    and command.get("exit_code") == 0 and isinstance(command.get("passed"), int)
                    and command.get("passed") > 0 and command.get("failed") == 0
                    for command in commands
                )
            else:
                launch = details.get("launch") if isinstance(details, dict) else None
                interactions = details.get("interactions") if isinstance(details, dict) else None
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
    ready = audit_pass and connection_pass and engineer_order_valid and len(passed_engineers) == len(ENGINEER_NAMES) and not missing_runtime

    return {
        "status": "READY_FOR_DEVELOPMENT" if ready else "VERIFICATION_INCOMPLETE",
        "development_ready": ready,
        "local_audit_status": audit.get("status", "NOT_RUN") if isinstance(audit, dict) else "NOT_RUN",
        "ide_agent_mcp_connection": "PASS" if connection_pass else "NOT_VERIFIED",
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
    path = session_path or (MCP_SERVER_ROOT / "runtime" / "session.json")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def evaluate_readiness_from_file(session_path: Path | None = None) -> dict[str, Any]:
    """Load and evaluate the latest persisted MCP readiness evidence."""
    return evaluate_readiness(load_readiness_evidence(session_path))
