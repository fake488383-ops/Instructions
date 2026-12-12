"""Evidence metadata checks; this module does not execute tests or authenticate host claims."""
from typing import Any

def verify_check_records(checks: list[dict[str, Any]]) -> dict[str, Any]:
    if not checks: return {"status": "NOT VERIFIED", "issues": ["No check records supplied"]}
    results = []
    for i, item in enumerate(checks):
        issues = []
        if not item.get("check_id"): issues.append("Missing check_id")
        if not item.get("timestamp"): issues.append("Missing timestamp")
        if item.get("status") not in {"PASS", "FAIL", "BLOCKED", "NOT VERIFIED", "N/A"}: issues.append("Invalid status")
        if item.get("status") == "PASS" and not item.get("evidence"): issues.append("PASS requires evidence")
        if item.get("status") == "N/A" and not item.get("applicability_reason"): issues.append("N/A requires applicability_reason")
        results.append({"index": i, "valid": not issues, "issues": issues})
    return {"status": "RECORDS_VALID" if all(x["valid"] for x in results) else "RECORDS_INVALID",
            "results": results, "meaning": "Record-shape validation only; not proof that reported checks actually ran."}
