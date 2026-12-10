"""Policy helpers for the universal autonomous self-healing workflow.

The connected AI agent performs local diagnosis and repair. This module provides
shared retry, duplicate-strategy, and verification policy; it does not execute
shell commands or make unreviewed project changes.
"""
from __future__ import annotations

ALLOWED_ATTEMPT_RESULTS = {"FIXED", "FAILED", "BLOCKED"}
ALLOWED_VERIFICATION_RESULTS = {"PASS", "FAIL", "BLOCKED", "NOT_VERIFIED"}


def validate_attempt_budget(value: int | None) -> int | None:
    """None means continue until PASS or a genuine safety/host blocker."""
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError("max_attempts positive integer ya None hona chahiye.")
    return value


def has_failed_strategy(attempts: list[dict], strategy: str) -> bool:
    key = strategy.strip().casefold()
    return any(a.get("result") == "FAILED" and a.get("strategy", "").strip().casefold() == key
               for a in attempts)


def status_after_attempt(result: str, attempt_count: int, max_attempts: int | None) -> str:
    result = result.strip().upper()
    if result not in ALLOWED_ATTEMPT_RESULTS:
        raise ValueError("Result FIXED, FAILED ya BLOCKED hona chahiye.")
    if result == "FIXED":
        return "awaiting_verification"
    if result == "BLOCKED":
        return "awaiting_approval"
    return "retry_ready" if max_attempts is None or attempt_count < max_attempts else "blocked_retry_budget_exhausted"


def status_after_verification(status: str, attempt_count: int, max_attempts: int | None) -> str:
    status = status.strip().upper()
    if status not in ALLOWED_VERIFICATION_RESULTS:
        raise ValueError("Verification status PASS, FAIL, BLOCKED ya NOT_VERIFIED hona chahiye.")
    if status == "PASS":
        return "resolved"
    if status == "BLOCKED":
        return "awaiting_approval"
    return "retry_ready" if max_attempts is None or attempt_count < max_attempts else "blocked_retry_budget_exhausted"
