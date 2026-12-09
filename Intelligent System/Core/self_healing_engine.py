"""Safe remediation planning; never executes fixes."""
from typing import Any

def propose_recovery(diagnosis: dict[str, Any], retry_limit: int = 2) -> dict[str, Any]:
    category = str(diagnosis.get("category", "UNKNOWN")).upper()
    actions = {"DEPENDENCY": ["Inspect lockfile and installed version", "Ask connected agent to apply an approved dependency correction", "Rerun the failing check"],
               "CONFIGURATION": ["Validate the authoritative configuration", "Restore from trusted version if invalid", "Rerun configuration self-check"],
               "PERMISSION": ["Inspect required access scope", "Request explicit authorization; do not bypass permissions"],
               "NETWORK": ["Check endpoint, DNS and service availability", "Retry only within caller-approved limits"],
               "TEST_FAILURE": ["Capture assertion and reproduction", "Route to owning Engineer", "Rerun exact test and affected suite"]}
    return {"status": "RECOVERY_PLAN_PROPOSED", "actions": actions.get(category, ["Collect reproducible evidence", "Escalate to the owning Engineer"]),
            "retry_limit": max(0, min(int(retry_limit), 5)), "automatic_execution": False,
            "approval_required_for_risky_changes": True}
