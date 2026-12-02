"""Evidence-based run gate."""
VALID = {"PASS", "FAIL", "PARTIAL", "BLOCKED", "NOT RUN", "NOT VERIFIED", "NOT APPLICABLE"}
def evaluate_run(run: dict, config: dict) -> dict:
    reasons = []
    checks = run.get("checks", [])
    sessions = run.get("engineer_sessions", [])
    if any(c.get("status") == "FAIL" for c in checks):
        return {"status": "FAIL", "reasons": ["At least one executed check failed."]}
    if any(c.get("required", True) and c.get("status") in {"BLOCKED", "NOT RUN", "NOT VERIFIED"} for c in checks):
        reasons.append("At least one required check is blocked, unrun or unverified.")
    if any(c.get("required", True) and c.get("status") not in VALID for c in checks):
        reasons.append("A required check has an invalid or missing result state.")
    if config.get("policies", {}).get("require_runtime_session_id", True):
        for s in sessions:
            if not s.get("evidence_valid"):
                reasons.append("Engineer session evidence is incomplete or invalid.")
                break
    if run.get("limitations"):
        reasons.append("Run has recorded limitations.")
    if reasons:
        return {"status": "NOT VERIFIED", "reasons": reasons}
    if not checks:
        return {"status": "NOT RUN", "reasons": ["No test checks were recorded."]}
    if all(c.get("status") == "NOT APPLICABLE" for c in checks):
        return {"status": "NOT APPLICABLE", "reasons": ["No applicable checks were identified."]}
    if all(c.get("status") == "PASS" or c.get("status") == "NOT APPLICABLE" for c in checks):
        return {"status": "PASS", "reasons": ["All recorded applicable checks passed."]}
    return {"status": "PARTIAL", "reasons": ["The run is incomplete."]}
