"""Lightweight governance gate for evidence-based development workflows."""
from __future__ import annotations
from datetime import datetime, timezone

def evaluate_startup(framework_audit: dict, adapter_profile: dict | None = None) -> dict:
    checks = {
        "framework_self_audit": framework_audit.get("status") == "PASS",
        "agent_mcp_connection": bool(adapter_profile and adapter_profile.get("mcp_connected") is True),
    }
    failed = [name for name, ok in checks.items() if not ok]
    return {
        "status": "READY" if not failed else "BLOCKED",
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "checks": {name: {"status": "PASS" if ok else "NOT VERIFIED"} for name, ok in checks.items()},
        "blocking": failed,
        "policy": "Never infer host permissions or capabilities from MCP connectivity alone."
    }

def evaluate_task_evidence(task: dict) -> dict:
    criteria = task.get("acceptance_criteria", [])
    results = task.get("results", [])
    failed = [r for r in results if r.get("status") == "FAIL"]
    missing = [c for c in criteria if c.get("status") != "PASS"]
    status = "FAIL" if failed else ("PASS" if criteria and not missing else "NOT VERIFIED")
    return {"status": status, "failed_results": len(failed),
            "unverified_criteria": len(missing),
            "policy": "A task passes only with all acceptance criteria explicitly PASS and no latest recorded failure."}
