"""Independent Intelligent Engine assessment and implementation gates."""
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
    selected = task.get("requested_implementation_engineers", task.get("selected_engineers", []))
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
    if unexpected_assessments:
        invalid_assessments.extend({"engineer": str(role), "reason": "Unexpected Engineer assessment role."}
                                   for role in unexpected_assessments)
    if not isinstance(selected, list):
        assignment_errors.append({"reason": "selected_engineers must be a list."})
    if not missing_assessments and not invalid_assessments and not blocked_assessments and not assignment_errors and selected != expected_owners:
        assignment_errors.append({"reason": "Implementation owners must exactly match the 25 assessment IMPLEMENT decisions.",
                                  "expected": expected_owners, "selected": selected})
    dispatch_receipts = task.get("dispatch_receipts", {})
    missing_dispatch_receipts = [role for role in ALL_ENGINEERS
                                 if not isinstance(dispatch_receipts, dict)
                                 or not isinstance(dispatch_receipts.get(role), dict)]
    invalid_dispatch_receipts = []
    if not missing_dispatch_receipts:
        receipt_values = [dispatch_receipts[role] for role in ALL_ENGINEERS]
        worker_ids = [item.get("worker_id") for item in receipt_values]
        execution_ids = [item.get("execution_id") for item in receipt_values]
        sessions = {item.get("dispatch_session_id") for item in receipt_values}
        try:
            starts = [datetime.fromisoformat(item.get("started_at", "")) for item in receipt_values]
            finishes = [datetime.fromisoformat(item.get("completed_at", "")) for item in receipt_values]
            overlapping = max(starts) < min(finishes)
        except (TypeError, ValueError):
            overlapping = False
        unexpected_receipts = [role for role in dispatch_receipts if role not in ALL_ENGINEERS]
        if (unexpected_receipts
                or len(set(worker_ids)) != len(ALL_ENGINEERS)
                or any(not str(value or "").strip() for value in worker_ids + execution_ids)
                or len(set(execution_ids)) != len(ALL_ENGINEERS)
                or len(sessions) != 1 or not next(iter(sessions), None)
                or not overlapping
                or any(stamp.tzinfo is None for stamp in starts + finishes)
                or any(not str(item.get("evidence_ref", "")).strip() for item in receipt_values)):
            invalid_dispatch_receipts.append("25 unique workers/executions, one session, overlapping timestamps and evidence references are required.")
        if callable(dispatch_receipt_verifier):
            for index, receipt in enumerate(receipt_values):
                try:
                    verified = dispatch_receipt_verifier(receipt)
                except Exception as exc:
                    verified = False
                    invalid_dispatch_receipts.append(f"Configured dispatch verifier failed for {ALL_ENGINEERS[index]}: {type(exc).__name__}.")
                if verified is not True:
                    invalid_dispatch_receipts.append(f"Configured dispatch verifier rejected {ALL_ENGINEERS[index]}.")
        # If no provider verifier API exists, the structural checks above still apply.
        # This provenance is connected-client-reported, not cryptographically attested.
    if not missing_assessments and not invalid_assessments and not blocked_assessments and not assignment_errors and (missing_dispatch_receipts or invalid_dispatch_receipts):
        return {"status": "DISPATCH_RECEIPTS_REQUIRED" if missing_dispatch_receipts else "DISPATCH_RECEIPTS_INVALID",
                "passed": False, "selected": selected, "expected_owners": expected_owners,
                "assessment_count": len(decisions), "missing_assessments": [],
                "invalid_assessments": [], "blocked_assessments": [],
                "assignment_errors": [], "missing_dispatch_receipts": missing_dispatch_receipts,
                "invalid_dispatch_receipts": invalid_dispatch_receipts, "missing_reports": [],
                "unresolved_reports": [], "accepted": [], "reporting_owner": "Intelligent Agent"}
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


