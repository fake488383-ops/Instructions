"""Validate Architecture Engineer self-test evidence without claiming runtime readiness."""
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "NO_CHANGE", "PARTIAL"}


def _has_items(value):
    return isinstance(value, list) and bool(value)


def verify_result(result, role=None):
    if not isinstance(result, dict):
        raise TypeError("result must be a dictionary")
    status = result.get("status")
    if status not in VALID_STATUSES:
        raise ValueError("invalid execution status")
    if not isinstance(result.get("summary"), str) or not result["summary"].strip():
        raise ValueError("summary is required")
    if status == "PASS":
        if not _has_items(result.get("checks_executed")) or not _has_items(result.get("evidence")):
            raise ValueError("PASS requires executed checks and inspectable evidence")
        if role is not None:
            test = result.get("self_test")
            if not isinstance(test, dict) or test.get("outcome") != "PASS":
                raise ValueError("Architecture Engineer PASS requires self_test.outcome=PASS")
            if not _has_items(test.get("checks")) or not _has_items(test.get("evidence")):
                raise ValueError("Engineer PASS requires self-test checks and evidence")
    if status == "NO_CHANGE" and not result.get("rationale"):
        raise ValueError("NO_CHANGE requires technical rationale")
    if status in {"FAIL", "BLOCKED", "PARTIAL"} and not (
        result.get("rationale") or result.get("limitations") or result.get("unresolved_issues")
    ):
        raise ValueError("non-PASS result requires a reason, limitation, or unresolved issue")
    recovery = result.get("recovery_attempts", [])
    if not isinstance(recovery, list):
        raise ValueError("recovery_attempts must be a list")
    return {
        "valid": True, "status": status, "quality_stage": "ENGINEER_SELF_TEST",
        "evidence_count": len(result.get("evidence", [])),
        "recovery_attempt_count": len(recovery)
    }
