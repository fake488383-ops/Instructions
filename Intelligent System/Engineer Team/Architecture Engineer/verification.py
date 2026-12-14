"""Validate execution evidence; not a replacement for domain tests or independent QA."""
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "NO_CHANGE", "PARTIAL"}
def verify_result(result):
    if not isinstance(result, dict):
        raise TypeError("result must be a dictionary")
    status = result.get("status")
    if status not in VALID_STATUSES:
        raise ValueError("invalid execution status")
    if not result.get("summary"):
        raise ValueError("summary is required")
    if status == "PASS" and (not result.get("evidence") or not result.get("checks_executed")):
        raise ValueError("PASS requires evidence and actual checks")
    if status == "NO_CHANGE" and not result.get("rationale"):
        raise ValueError("NO_CHANGE requires technical rationale")
    return {"valid": True, "status": status, "evidence_count": len(result.get("evidence", []))}
