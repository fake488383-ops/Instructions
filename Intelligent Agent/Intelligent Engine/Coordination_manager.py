"""Engine-owned task evidence evaluation and reporting decisions.

The connected AI Agent performs host execution and activates Engineer profiles.
This module validates submitted evidence and decides the next workflow stage.
It never performs product-code edits or host commands.
"""
from __future__ import annotations

from typing import Any

DOMAIN_ENGINEERS = (
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
)
QA_ROLES = ("QA Automation Engineer", "QA Testing Engineer")
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "IN_PROGRESS", "NO_CHANGE"}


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
    if status == "NO_CHANGE":
        if not str(report.get("rationale", "")).strip():
            errors.append("NO_CHANGE requires a written rationale.")
    else:
        if not str(report.get("completed_work", "")).strip() and status == "PASS":
            errors.append("PASS requires a completed_work summary.")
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


def evaluate_engineering_gate(task: dict[str, Any]) -> dict[str, Any]:
    selected = task.get("selected_engineers", [])
    reports = task.get("engineer_reports", {})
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
        elif str(report.get("status", "")).upper() in {"PASS", "NO_CHANGE"}:
            accepted.append(role)
        else:
            unresolved.append({"engineer": role, "status": report.get("status"),
                               "evidence": report.get("evidence", [])})
    passed = not missing and not unresolved
    return {
        "status": "PASS" if passed else "WAITING_FOR_ENGINEERS" if missing else "REPAIR_REQUIRED",
        "passed": passed, "selected": selected, "accepted": accepted,
        "missing_reports": missing, "unresolved_reports": unresolved,
        "reporting_owner": "Intelligent Engine",
    }


def _qa_evidence_is_executed(role: str, result: dict[str, Any]) -> tuple[bool, str]:
    """Require machine-checkable execution evidence; prose claims and check names are insufficient."""
    import json
    raw = result.get("evidence", "")
    try:
        evidence = json.loads(raw) if isinstance(raw, str) else raw
    except (TypeError, ValueError):
        return False, "Evidence must be a JSON object containing actual execution details."
    if not isinstance(evidence, dict):
        return False, "Evidence must be a JSON object."
    if result.get("status") == "NOT_APPLICABLE":
        valid = bool(result.get("reason")) and evidence.get("not_applicable") is True and bool(evidence.get("discovery_evidence"))
        return valid, "NOT_APPLICABLE requires concrete discovery evidence proving no applicable runnable target."
    if role == "QA Automation Engineer":
        commands = evidence.get("commands")
        valid_commands = isinstance(commands, list) and bool(commands) and all(
            isinstance(item, dict) and str(item.get("command", "")).strip()
            and str(item.get("working_directory", "")).strip()
            and item.get("exit_code") == 0
            and isinstance(item.get("passed"), int) and item.get("passed") > 0
            and item.get("failed") == 0
            for item in commands
        )
        return valid_commands, "Automation PASS requires executed commands, working directories, zero exit codes, passing test counts, and zero failures."
    launch = evidence.get("launch")
    interactions = evidence.get("interactions")
    valid_launch = (
        isinstance(launch, dict)
        and bool(str(launch.get("artifact_path", "")).strip())
        and launch.get("attempted") is True
        and launch.get("result") == "PASS"
        and isinstance(launch.get("pid"), int) and launch.get("pid") > 0
        and isinstance(interactions, list) and bool(interactions)
        and all(isinstance(item, dict) and str(item.get("action", "")).strip()
                and item.get("result") == "PASS" and str(item.get("evidence", "")).strip()
                for item in interactions)
    )
    return valid_launch, "QA Testing PASS requires the actual application artifact, a successful launch attempt, and passing real UI/workflow interactions."


def evaluate_qa_gate(task: dict[str, Any]) -> dict[str, Any]:
    qa = task.get("qa", {})
    missing, failed, passed = [], [], []
    for role, key in ((QA_ROLES[0], "automation"), (QA_ROLES[1], "manual")):
        result = qa.get(key) if isinstance(qa, dict) else None
        if not isinstance(result, dict):
            missing.append(role)
            continue
        status = str(result.get("status", "")).upper()
        evidence_ok, evidence_reason = _qa_evidence_is_executed(role, result)
        if status == "PASS" and evidence_ok and isinstance(result.get("checks"), list) and result["checks"]:
            passed.append(role)
        elif status == "NOT_APPLICABLE" and evidence_ok:
            passed.append(role)
        else:
            failed.append({"role": role, "status": status or "NOT_REPORTED",
                           "findings": result.get("findings", []), "evidence": result.get("evidence", ""),
                           "evidence_validation": evidence_reason})
    return {
        "status": "PASS" if not missing and not failed else "WAITING_FOR_QA" if missing else "REPAIR_REQUIRED",
        "passed": not missing and not failed, "accepted": passed,
        "missing_reports": missing, "failures": failed,
    }


def build_next_action(task: dict[str, Any]) -> dict[str, Any]:
    """Return the next Engine decision; actual activation/execution remains with the connected AI Agent."""
    host_operations = task.get("host_operations", [])
    failed_host = [item for item in host_operations if str(item.get("status", "")).upper() in {"FAIL", "BLOCKED"}]
    if failed_host:
        latest = failed_host[-1]
        status = "HOST_REPAIR_REQUIRED" if str(latest.get("status")).upper() == "FAIL" else "HOST_BLOCKED"
        return {"status": status, "host_operation": latest, "next_owner": "Connected AI Agent",
                "coordinator": "Intelligent Engine",
                "next_action": "Engine diagnoses the host-level failure and directs the connected AI Agent to perform an authorized corrective host operation; do not route it to a Domain Engineer unless it is proven to be a product-domain defect."}
    engineering = evaluate_engineering_gate(task)
    if engineering["status"] != "PASS":
        return {"status": engineering["status"], "engineering_gate": engineering,
                "next_owner": "Intelligent Engine",
                "next_action": "Collect missing Engineer reports or assign evidence-backed repairs to the responsible Domain Engineer."}
    qa = evaluate_qa_gate(task)
    if qa["status"] != "PASS":
        if qa["status"] == "REPAIR_REQUIRED":
            repairs = []
            for failure in qa["failures"]:
                for finding in failure.get("findings") or []:
                    owner = finding.get("responsible_engineer") or finding.get("owner")
                    if owner in DOMAIN_ENGINEERS and finding.get("evidence") and finding.get("summary"):
                        repairs.append({"engineer": owner, "reported_by": failure["role"],
                                        "summary": finding["summary"], "evidence": finding["evidence"]})
            return {"status": "REPAIR_REQUIRED", "engineering_gate": engineering, "qa_gate": qa,
                    "repair_assignments": repairs, "next_owner": "Intelligent Engine",
                    "next_action": "Assign each evidenced defect to its owning Domain Engineer; after repair and self-test, rerun both relevant QA tracks."}
        return {"status": "WAITING_FOR_QA", "engineering_gate": engineering, "qa_gate": qa,
                "qa_to_activate": qa["missing_reports"], "next_owner": "Intelligent Engine",
                "next_action": "Activate the missing independent QA role(s) and collect their evidence-backed reports."}
    return {"status": "COMPLETED", "engineering_gate": engineering, "qa_gate": qa,
            "next_owner": "Intelligent Engine",
            "next_action": "Generate and display the Task Final Report from the collected evidence."}


def classify_issue(owner: str | None) -> dict[str, str]:
    """Keep host/infrastructure work with the connected AI Agent, not a Domain Engineer."""
    if owner in DOMAIN_ENGINEERS:
        return {"owner_type": "DOMAIN_ENGINEER", "owner": owner}
    return {"owner_type": "CONNECTED_AI_AGENT", "owner": "Connected AI Agent",
            "coordinator": "Intelligent Engine",
            "rule": "Engine diagnoses and directs authorized host operations through the connected AI Agent."}
