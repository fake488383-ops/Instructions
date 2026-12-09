"""Evidence and safety compliance checks for reported task outcomes."""
from typing import Any
from Core.safety_policy_engine import evaluate_action
from Core.verification_engine import verify_check_records

def review_compliance(task: dict[str, Any], check_records: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    reports = task.get("reports", [])
    latest = reports[-1] if reports else {}
    evidence = latest.get("evidence", [])
    status = latest.get("status", task.get("status", "NOT VERIFIED"))
    issues = []
    if status == "PASS" and not evidence: issues.append("PASS result has no supplied evidence")
    if status == "PASS" and not latest.get("summary"): issues.append("PASS result has no summary")
    record_review = verify_check_records(check_records or []) if check_records else {"status": "NOT VERIFIED", "results": [], "meaning": "No structured check records supplied"}
    return {"status": "COMPLIANT_FOR_REVIEW" if not issues and bool(check_records) and record_review["status"] == "RECORDS_VALID" else "REVIEW_REQUIRED",
            "task_status": status, "issues": issues, "check_record_review": record_review,
            "limitations": ["Evidence references are not independently authenticated here.", "This does not run tests or inspect IDE diagnostics."]}

def review_action(action: str, approved: bool = False) -> dict[str, Any]:
    return evaluate_action(action, explicit_approval=approved)
