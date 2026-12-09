"""Centralized conservative policy evaluation for requested actions."""
from typing import Any
RISK_TERMS = {"paid": "PAID", "purchase": "PAID", "delete": "DESTRUCTIVE", "reset --hard": "DESTRUCTIVE", "production": "PRODUCTION", "deploy": "PRODUCTION", "sudo": "PRIVILEGED", "admin": "PRIVILEGED"}
def evaluate_action(action: str, explicit_approval: bool = False) -> dict[str, Any]:
    text = action.casefold(); risks = sorted({risk for term, risk in RISK_TERMS.items() if term in text})
    required = bool(risks)
    return {"allowed_to_proceed": not required or explicit_approval, "risk_categories": risks,
            "approval_required": required, "approval_observed": bool(explicit_approval),
            "policy": "Conservative keyword screening only; host must enforce actual permissions."}
