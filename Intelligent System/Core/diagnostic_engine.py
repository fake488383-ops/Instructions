"""Deterministic failure classification from caller-supplied diagnostic text."""
from typing import Any
RULES = {"DEPENDENCY": ("module not found", "no module named", "dependency", "package not found"),
         "CONFIGURATION": ("invalid json", "config", "missing key", "configuration"),
         "PERMISSION": ("permission denied", "access denied", "unauthorized", "forbidden"),
         "NETWORK": ("connection refused", "timeout", "dns", "network unreachable"),
         "TEST_FAILURE": ("assertionerror", "test failed", "failed:")}
def classify_failure(message: str) -> dict[str, Any]:
    text = message.casefold(); matches = [k for k, terms in RULES.items() if any(t in text for t in terms)]
    category = matches[0] if matches else "UNKNOWN"
    return {"category": category, "matched_categories": matches, "source": "SUPPLIED_TEXT_HEURISTIC",
            "root_cause_confirmed": False, "requires_engineer_review": True}
