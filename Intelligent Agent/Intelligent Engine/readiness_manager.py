"""Evidence-based initial readiness evaluation owned by Intelligent Engine."""
from __future__ import annotations

import json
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
    "live_agent_task_round_trip",
    "all_25_engineer_assessments",
    "qa_automation",
    "qa_testing",
    "task_state_persistence",
    "host_permission_enforcement",
    "project_root_cleanliness_and_path_containment",
    "desktop_application_launch_and_gui_smoke_test",
)


def evaluate_readiness(session: dict[str, Any]) -> dict[str, Any]:
    """Evaluate raw MCP evidence; missing, NO_CHANGE, stale, or failed checks block Ready."""
    audit = session.get("local_audit")
    connection = session.get("agent_connection")
    engineer_checks = session.get("engineer_checks") or {}
    runtime_checks = session.get("runtime_checks") or {}
    recorded_order = list(engineer_checks.keys())
    engineer_order_valid = recorded_order == ENGINEER_NAMES[:len(recorded_order)]

    passed_engineers = [
        role for role in ENGINEER_NAMES
        if isinstance(engineer_checks.get(role), dict)
        and engineer_checks[role].get("status") == "PASS"
        and bool(str(engineer_checks[role].get("evidence", "")).strip())
    ]
    missing_engineers = [role for role in ENGINEER_NAMES if role not in passed_engineers]

    passed_runtime = []
    missing_runtime = []
    for name in REQUIRED_RUNTIME_CHECKS:
        item = runtime_checks.get(name)
        status = item.get("status") if isinstance(item, dict) else None
        evidence = str(item.get("evidence", "")).strip() if isinstance(item, dict) else ""
        valid = status == "PASS" and bool(evidence)
        if name == "desktop_application_launch_and_gui_smoke_test" and status == "NOT_APPLICABLE" and evidence:
            valid = True
        if valid:
            passed_runtime.append(name)
        else:
            missing_runtime.append(name)

    audit_pass = isinstance(audit, dict) and audit.get("status") == "PASS"
    connection_pass = (
        isinstance(connection, dict)
        and connection.get("status") == "PASS"
        and bool(str(connection.get("client_name", "")).strip())
        and bool(str(connection.get("verified_at", "")).strip())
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
        "note": "Development Ready requires a current live MCP handshake, all 25 Engineer activation/communication PASS records, and every mandatory runtime check with evidence. QA tool installation is task-driven, not a readiness baseline.",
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
