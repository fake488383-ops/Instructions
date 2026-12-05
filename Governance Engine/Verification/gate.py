"""Evidence-based run gate."""
from __future__ import annotations

VALID = {"PASS", "FAIL", "PARTIAL", "BLOCKED", "NOT RUN", "NOT VERIFIED", "NOT APPLICABLE"}
CLOSED_DEFECT_STATES = {"CLOSED", "RESOLVED", "FIXED", "VERIFIED", "ACCEPTED"}


def evaluate_run(run: dict, config: dict) -> dict:
    checks = run.get("checks", [])
    sessions = run.get("engineer_sessions", [])

    if any(c.get("required", True) and c.get("status") == "FAIL" for c in checks):
        return {"status": "FAIL", "reasons": ["At least one required executed check failed."]}
    if any(c.get("required", True) and c.get("status") == "BLOCKED" for c in checks):
        return {"status": "BLOCKED", "reasons": ["At least one required check is blocked."]}
    if any(c.get("required", True) and c.get("status") in {"NOT RUN", "NOT VERIFIED"} for c in checks):
        return {"status": "NOT VERIFIED", "reasons": ["At least one required check is unrun or unverified."]}
    if any(c.get("required", True) and c.get("status") not in VALID for c in checks):
        return {"status": "NOT VERIFIED", "reasons": ["A required check has an invalid or missing result state."]}

    unresolved_high = [
        defect for defect in run.get("defects", [])
        if str(defect.get("severity", "")).upper() in {"CRITICAL", "HIGH"}
        and str(defect.get("status", defect.get("state", "OPEN"))).upper() not in CLOSED_DEFECT_STATES
    ]
    if unresolved_high:
        return {
            "status": "FAIL",
            "reasons": [f"{len(unresolved_high)} unresolved critical/high severity defect(s) remain."],
        }

    if config.get("policies", {}).get("require_runtime_session_id", True):
        invalid = [s for s in sessions if not s.get("evidence_valid")]
        if invalid:
            return {"status": "NOT VERIFIED", "reasons": ["Engineer session evidence is incomplete or invalid."]}

    valid_sessions = [s for s in sessions if s.get("evidence_valid")]
    session_ids = [s.get("runtime_session_id") for s in valid_sessions]
    if len(session_ids) != len(set(session_ids)):
        return {"status": "NOT VERIFIED", "reasons": ["Duplicate runtime session IDs cannot prove independent Engineer execution."]}

    expected_roles = set(run.get("required_engineer_roles", []))
    observed_roles = {
        s.get("role_id") for s in valid_sessions
        if s.get("dispatch_state") == "COMPLETED"
    }
    missing_roles = sorted(expected_roles - observed_roles)
    if missing_roles:
        return {"status": "NOT VERIFIED", "reasons": [f"Required Engineer sessions missing: {', '.join(missing_roles)}"]}

    if run.get("limitations"):
        return {"status": "NOT VERIFIED", "reasons": ["Run has recorded limitations."]}
    if not checks:
        return {"status": "NOT RUN", "reasons": ["No test checks were recorded."]}
    if all(c.get("status") == "NOT APPLICABLE" for c in checks):
        return {"status": "NOT APPLICABLE", "reasons": ["No applicable checks were identified."]}
    if all(c.get("status") in {"PASS", "NOT APPLICABLE"} for c in checks):
        return {"status": "PASS", "reasons": ["All recorded applicable checks passed and no unresolved critical/high defects remain."]}
    return {"status": "PARTIAL", "reasons": ["The run is incomplete."]}
