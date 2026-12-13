"""Recovery planner only. Kilo Code performs the returned host action through MCP."""
from __future__ import annotations

from Core.state import now


class Recovery:
    def __init__(self, max_attempts: int = 2):
        self.max_attempts = max(0, min(int(max_attempts), 5))

    def plan(self, failure: dict, attempt: int) -> dict:
        if not isinstance(failure, dict):
            raise TypeError("failure must be an object")
        if attempt < 1 or attempt > self.max_attempts:
            return {
                "status": "RETRY_LIMIT_REACHED",
                "attempt": attempt,
                "created_at": now(),
                "host_execution_required": False,
            }
        return {
            "status": "REPAIR_PLAN_READY",
            "attempt": attempt,
            "created_at": now(),
            "failure": failure,
            "host_executor": "Kilo Code through MCP",
            "host_execution_required": True,
            "policy": "Use only explicitly pre-authorized host capabilities; continue unaffected work and never self-grant permissions.",
        }

    def verify(self, repair_result: dict, fresh_health: dict) -> dict:
        passed = (
            isinstance(repair_result, dict)
            and str(repair_result.get("status", "")).upper() in {"PASS", "REPAIRED"}
            and isinstance(repair_result.get("evidence"), str)
            and bool(repair_result["evidence"].strip())
            and isinstance(fresh_health, dict)
            and fresh_health.get("healthy") is True
        )
        return {
            "status": "PASS" if passed else "NOT_VERIFIED",
            "repair_result": repair_result,
            "fresh_health": fresh_health,
            "verified_at": now(),
        }
