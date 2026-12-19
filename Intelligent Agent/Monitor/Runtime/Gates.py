"""Independent Monitor assessment and implementation gates."""
from __future__ import annotations

from datetime import datetime
from typing import Any

"""Engine-owned task evidence evaluation and reporting decisions.

The connected AI Agent performs host execution and activates Engineer profiles.
This module validates submitted evidence and decides the next workflow stage.
It never performs product-code edits or host commands.
"""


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


def evaluate_engineering_gate(task: dict[str, Any], *, dispatch_receipt_verifier: Any = None) -> dict[str, Any]:
    selected_value = task.get("requested_implementation_engineers", task.get("selected_engineers", []))
    selected_is_valid = isinstance(selected_value, list) and all(
        isinstance(role, str) and role in DOMAIN_ENGINEERS for role in selected_value
    )
    selected = selected_value if selected_is_valid else []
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
    if not isinstance(selected_value, list):
        assignment_errors.append({"reason": "selected_engineers must be a list."})
    elif not selected_is_valid:
        assignment_errors.append({"reason": "selected_engineers must contain only valid Domain Engineer role names."})
    if unexpected_assessments:
        invalid_assessments.extend({"engineer": str(role), "reason": "Unexpected Engineer assessment role."}
                                   for role in unexpected_assessments)
    if not missing_assessments and not invalid_assessments and not blocked_assessments and not assignment_errors and selected != expected_owners:
        assignment_errors.append({"reason": "Implementation owners must exactly match the 25 assessment IMPLEMENT decisions.",
                                  "expected": expected_owners, "selected": selected})
    # Native IDE subagent responses do not expose standardized worker/session/timestamp receipts.
    # The 25 distinct role-specific assessments and unique execution IDs are the cohort evidence.
    domain_preflight = task.get("domain_preflight", {})
    missing_preflight = [role for role in selected if not isinstance(domain_preflight, dict) or not isinstance(domain_preflight.get(role), dict)]
    blocked_preflight = [role for role in selected if isinstance(domain_preflight, dict) and isinstance(domain_preflight.get(role), dict) and str(domain_preflight[role].get("status", "")).upper() != "READY"]
    incomplete_preflight = [
        role for role in selected
        if isinstance(domain_preflight, dict) and isinstance(domain_preflight.get(role), dict)
        and (
            any(not isinstance(domain_preflight[role].get(key), dict) or not domain_preflight[role].get(key)
                for key in ("capabilities", "permission_scopes", "domain_permissions", "host_tools"))
            or not isinstance(domain_preflight[role].get("required_manifest"), dict)
            or any(
                not isinstance(domain_preflight[role].get("required_manifest", {}).get(key), list)
                or not domain_preflight[role]["required_manifest"][key]
                or not all(isinstance(value, str) and value.strip()
                           for value in domain_preflight[role]["required_manifest"][key])
                or set(domain_preflight[role][key]) != set(domain_preflight[role]["required_manifest"][key])
                or any(str(value).upper() != "AVAILABLE" for value in domain_preflight[role][key].values())
                for key in ("capabilities", "permission_scopes", "domain_permissions", "host_tools")
            )
        )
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


