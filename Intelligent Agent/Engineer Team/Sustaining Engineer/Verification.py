"""Validate Engineer self-test or designated independent final-QA evidence."""
VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "NO_CHANGE", "PARTIAL"}
QA_ROLES = {"QA Automation Engineer", "QA Testing Engineer"}


def _has_items(value):
    return isinstance(value, list) and bool(value)


def verify_result(result, role=None):
    if not isinstance(result, dict):
        raise TypeError("result must be a dictionary")
    status = result.get("status")
    if status not in VALID_STATUSES:
        raise ValueError("invalid execution status")
    if not result.get("summary"):
        raise ValueError("summary is required")
    if status == "PASS":
        if not _has_items(result.get("checks_executed")) or not _has_items(result.get("evidence")):
            raise ValueError("PASS requires executed checks and inspectable evidence")
        if role in QA_ROLES:
            qa = result.get("final_qa")
            expected = "AUTOMATED_FINAL_QA" if role == "QA Automation Engineer" else "MANUAL_FINAL_QA"
            if not isinstance(qa, dict) or qa.get("outcome") != "PASS" or qa.get("kind") != expected:
                raise ValueError(f"QA PASS requires final_qa.outcome=PASS and kind={expected}")
            if not _has_items(qa.get("checks")) or not _has_items(qa.get("evidence")):
                raise ValueError("QA PASS requires executed QA checks and evidence")
        elif role is not None:
            test = result.get("self_test")
            if not isinstance(test, dict) or test.get("outcome") != "PASS":
                raise ValueError("Engineer PASS requires self_test.outcome=PASS")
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
        "valid": True, "status": status,
        "quality_stage": "FINAL_QA" if role in QA_ROLES else "ENGINEER_SELF_TEST",
        "evidence_count": len(result.get("evidence", [])),
        "recovery_attempt_count": len(recovery)
    }
