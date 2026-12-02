"""Validate evidence for real independent agent sessions; never synthesize identity."""
REQUIRED = ("role_id", "work_item_id", "runtime_session_id", "dispatch_state", "retrieved_output")
def validate_session_evidence(session: dict) -> tuple[bool, list[str]]:
    if not isinstance(session, dict):
        return False, ["session record must be an object"]
    issues = [f"missing:{key}" for key in REQUIRED if not session.get(key)]
    if session.get("simulated") is True:
        issues.append("simulated sessions are forbidden as execution evidence")
    if session.get("parent_summary_only") is True:
        issues.append("parent summary is not independent session output")
    if session.get("dispatch_state") not in {"RUNNING", "COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"}:
        issues.append("dispatch_state is not a recognized observed runtime state")
    return not issues, issues
