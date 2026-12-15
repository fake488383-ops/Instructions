"""Engineer-owned autonomy controls. This module is local to this Engineer's domain."""
from pathlib import Path
from datetime import datetime, timezone

VALID_STATUSES = {"PASS", "FAIL", "BLOCKED", "NO_CHANGE", "PARTIAL"}

def inspect_capabilities(required, available):
    """Return explicit missing capabilities; never infer that a tool is available."""
    available = set(available or [])
    required = sorted(set(required or []))
    return {"ready": all(item in available for item in required),
            "available": [item for item in required if item in available],
            "missing": [item for item in required if item not in available]}

def validate_evidence(result):
    """Reject unsupported PASS claims; evidence must identify executed checks."""
    if not isinstance(result, dict):
        raise TypeError("result must be a dictionary")
    status = result.get("status")
    if status not in VALID_STATUSES:
        raise ValueError("invalid status")
    if not result.get("summary"):
        raise ValueError("summary is required")
    checks = result.get("checks_executed")
    evidence = result.get("evidence")
    if status == "PASS":
        if not isinstance(checks, list) or not checks:
            raise ValueError("PASS requires a non-empty checks_executed list")
        if not isinstance(evidence, list) or not evidence:
            raise ValueError("PASS requires locatable execution evidence")
        for item in checks:
            if not isinstance(item, dict) or not item.get("name") or not item.get("result"):
                raise ValueError("each check requires name and actual result")
        for item in evidence:
            if not isinstance(item, dict) or not (item.get("path") or item.get("uri")):
                raise ValueError("each evidence item requires a path or URI")
    if status == "NO_CHANGE" and not result.get("rationale"):
        raise ValueError("NO_CHANGE requires a technical rationale")
    return {"valid": True, "status": status, "validated_at": datetime.now(timezone.utc).isoformat()}

def resolve_workspace_path(workspace, candidate):
    """Resolve a candidate and reject paths escaping the authorized workspace."""
    root = Path(workspace).resolve(strict=True)
    target = (root / candidate).resolve(strict=False)
    try:
        target.relative_to(root)
    except ValueError as exc:
        raise PermissionError("path escapes authorized workspace") from exc
    return target

def recovery_decision(failure, attempts, max_attempts=3):
    """Return a bounded next step; never convert a failure into PASS."""
    if not failure or not str(failure).strip():
        raise ValueError("failure description is required")
    if attempts < 0:
        raise ValueError("attempts cannot be negative")
    if attempts >= max_attempts:
        return {"action": "ESCALATE", "status": "BLOCKED", "reason": "retry limit reached"}
    return {"action": "DIAGNOSE_AND_RETRY", "status": "IN_PROGRESS",
            "attempt": attempts + 1, "failure": str(failure)}

def completion_status(domain_result, required_qa_results=()):
    """A domain PASS is insufficient when required independent QA is not PASS."""
    statuses = [domain_result, *required_qa_results]
    if any(status == "FAIL" for status in statuses):
        return "FAIL"
    if any(status in {"BLOCKED", "PARTIAL"} for status in statuses):
        return "BLOCKED"
    return "PASS" if statuses and all(status in {"PASS", "NO_CHANGE"} for status in statuses) else "BLOCKED"
