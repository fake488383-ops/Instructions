"""Checkpoint and rollback coordination helpers; no Git mutation is executed here."""
from typing import Any

def validate_rollback_request(checkpoint_id: str, approval_phrase: str, has_uncommitted_changes: bool) -> dict[str, Any]:
    if not checkpoint_id.strip(): raise ValueError("checkpoint_id is required")
    expected = f"ROLLBACK {checkpoint_id}"
    if approval_phrase != expected: return {"status": "APPROVAL_REQUIRED", "required_phrase": expected, "rollback_executed": False}
    if has_uncommitted_changes: return {"status": "BLOCKED", "reason": "Uncommitted changes must be reviewed before rollback", "rollback_executed": False}
    return {"status": "ROLLBACK_PLAN_READY", "checkpoint_id": checkpoint_id, "rollback_executed": False,
            "requires_separate_user_confirmation": True}
