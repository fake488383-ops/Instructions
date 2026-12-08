"""Lightweight governance gate for evidence-based development workflows."""
from __future__ import annotations
from datetime import datetime, timezone

def evaluate_startup(framework_audit: dict, adapter_profile: dict | None = None) -> dict:
    checks = {"framework_self_audit": framework_audit.get("status") == "PASS",
        "agent_mcp_connection": bool(adapter_profile and adapter_profile.get("mcp_connected") is True
            and isinstance(adapter_profile.get("agent_id"), str) and adapter_profile.get("agent_id").strip()
            and isinstance(adapter_profile.get("evidence"), list) and any(
                isinstance(item, str) and item.strip() for item in adapter_profile.get("evidence", [])))}
    failed = [name for name, ok in checks.items() if not ok]
    return {"status": "READY" if not failed else "BLOCKED", "checked_at": datetime.now(timezone.utc).isoformat(),
        "checks": {name: {"status": "PASS" if ok else "NOT VERIFIED"} for name, ok in checks.items()},
        "blocking": failed, "policy": "Never infer host permissions or capabilities from MCP connectivity alone."}

def evaluate_task_evidence(task: dict) -> dict:
    """Evaluate the actual task-store schema; no missing QA evidence can produce PASS."""
    acceptance = task.get("acceptance_results", {})
    criteria = task.get("acceptance_criteria", [])
    if isinstance(acceptance, dict):
        criterion_results = [acceptance.get(name, {}) for name in criteria]
    else:
        criterion_results = [item for item in acceptance if isinstance(item, dict)]
    criterion_statuses = [item.get("status", "NOT VERIFIED") for item in criterion_results]
    criteria_missing_evidence = [item for item in criterion_results
        if item.get("status") == "PASS" and not (
            isinstance(item.get("evidence"), list) and any(isinstance(proof, str) and proof.strip() for proof in item["evidence"]))]
    raw_results = task.get("checks", task.get("results", []))
    latest = {}
    for item in raw_results:
        if isinstance(item, dict):
            latest[item.get("test_name", item.get("name", str(len(latest))))] = item
    failed = [item for item in latest.values() if item.get("status") == "FAIL"]
    missing_criteria = [status for status in criterion_statuses if status != "PASS"]
    missing_check_evidence = [item for item in latest.values()
        if item.get("status") == "PASS" and not (
            isinstance(item.get("evidence"), list) and any(isinstance(proof, str) and proof.strip() for proof in item["evidence"]))]
    invalid_results = [item for item in latest.values() if item.get("status") not in {"PASS", "FAIL", "NOT VERIFIED"}]
    open_feedback = [item for item in task.get("feedback", []) if item.get("resolved_at") is None]
    missing_checks = not latest or any(item.get("status") != "PASS" for item in latest.values())
    evidence_missing = bool(criteria_missing_evidence or missing_check_evidence)
    status = "FAIL" if failed else ("PASS" if criterion_statuses and not missing_criteria and not missing_checks
        and not evidence_missing and not invalid_results and not open_feedback else "NOT VERIFIED")
    return {"status": status, "failed_results": len(failed),
        "unverified_criteria": len(missing_criteria), "latest_check_count": len(latest),
        "missing_evidence_criteria": len(criteria_missing_evidence),
        "missing_evidence_checks": len(missing_check_evidence),
        "invalid_results": len(invalid_results), "open_feedback": len(open_feedback),
        "policy": "A task passes only when every acceptance criterion and latest QA check has explicit PASS status plus non-empty evidence."}
