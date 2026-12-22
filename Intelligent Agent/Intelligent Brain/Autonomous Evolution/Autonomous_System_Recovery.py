"""Autonomous System Recovery capability for Intelligent Brain.

This capability diagnoses persisted verification failures and produces an
evidence-gated recovery contract. It never executes host commands or edits
project files; the connected IDE AI Agent performs authorized operations.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

CAPABILITY = "Autonomous_System_Recovery"
DOMAIN = "Intelligent Brain"
PURPOSE = (
    "Classify verification failures and coordinate diagnosis, owner-routed "
    "repair, retesting, regression checks and evidence-based re-audit."
)

RECOVERABLE_RESULTS = {"FAIL"}
EXTERNAL_RESULTS = {"BLOCKED"}
VALID_RESULTS = {"PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}


def _validate_context(context: Any) -> dict:
    if not isinstance(context, dict):
        raise TypeError("context must be a dictionary")
    checks = context.get("failed_checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError("failed_checks must be a non-empty list")
    for item in checks:
        if not isinstance(item, dict):
            raise ValueError("Each failed check must be a dictionary")
        if not isinstance(item.get("check_id"), str) or not item["check_id"].strip():
            raise ValueError("Each failed check requires check_id")
        if item.get("result") not in VALID_RESULTS - {"PASS", "NOT_APPLICABLE"}:
            raise ValueError("Recovery accepts only FAIL or BLOCKED checks")
        if not isinstance(item.get("owner"), str) or not item["owner"].strip():
            raise ValueError("Each failed check requires an owner")
        attempts = item.get("attempts", [])
        if not isinstance(attempts, list) or any(not isinstance(x, dict) for x in attempts):
            raise ValueError("attempts must be a list of evidence dictionaries")
    return context


def analyze_failure(context: dict) -> dict:
    """Return a repair/retest plan from actual persisted failure evidence."""
    context = _validate_context(context)
    plans = []
    for item in context["failed_checks"]:
        result = item["result"]
        attempts = item.get("attempts", [])
        evidence = item.get("latest_evidence", {})
        summary = evidence.get("summary", "") if isinstance(evidence, dict) else ""
        if result in EXTERNAL_RESULTS:
            classification = "EXTERNAL_BLOCKER"
            next_steps = [
                "Preserve the current checkpoint and exact blocker evidence.",
                "Identify the missing host capability, permission, credential or external dependency.",
                "Request only the specific owner intervention required; resume from this checkpoint afterward.",
            ]
            execution_allowed = False
        else:
            classification = "RECOVERABLE_FAILURE"
            next_steps = [
                "Collect the failing command, exit code, complete relevant logs and reproduction details.",
                "Determine whether the cause is a Brain/framework defect, MCP/host integration defect, test defect or domain-owned defect.",
                "Assign the repair to the exact owning component or Domain Engineer; keep changes within its ownership.",
                "Execute the smallest reversible repair through the connected IDE AI Agent.",
                "Run the repair owner's focused self-tests, then targeted tests and relevant regression tests.",
                "Request independent QA Automation and QA Testing verification where applicable.",
                "Record a fresh evidence-backed result for the same check, then request the next Brain checkpoint.",
            ]
            execution_allowed = True
        plans.append({
            "check_id": item["check_id"],
            "owner": item["owner"],
            "classification": classification,
            "attempt_count": len(attempts),
            "latest_failure_summary": summary,
            "strategy": "Use a materially different diagnosis or repair after each unsuccessful attempt; never replay an unchanged failing action.",
            "next_steps": next_steps,
            "host_execution_required": execution_allowed,
            "execution_claimed": False,
        })

    blockers = [p for p in plans if p["classification"] == "EXTERNAL_BLOCKER"]
    recoverable = [p for p in plans if p["classification"] == "RECOVERABLE_FAILURE"]
    return {
        "capability": CAPABILITY,
        "domain": DOMAIN,
        "status": "EXTERNAL_BLOCKER" if blockers and not recoverable else "RECOVERY_REQUIRED",
        "purpose": PURPOSE,
        "recoverable_failure_count": len(recoverable),
        "external_blocker_count": len(blockers),
        "plans": plans,
        "loop": [
            "DIAGNOSE",
            "ROUTE_TO_OWNER",
            "REPAIR",
            "OWNER_SELF_TEST",
            "TARGETED_RETEST",
            "REGRESSION_TEST",
            "INDEPENDENT_QA",
            "PERSIST_EVIDENCE",
            "BRAIN_RE_AUDIT",
        ],
        "retry_policy": {
            "fixed_retry_limit": None,
            "repeat_unchanged_action": False,
            "continue_while": "A safe, authorized, materially new recovery action remains.",
            "pause_only_when": "A proven external authority, credential, permission, host capability, hardware or service blocker prevents progress.",
            "no_progress_detection": "Compare failure signatures and require a changed diagnosis or repair strategy after an unsuccessful attempt.",
        },
        "safety": {
            "brain_decides_and_audits": True,
            "connected_ide_agent_executes_host_actions": True,
            "mcp_is_gateway_only": True,
            "protected_files": ["AGENTS.md"],
            "destructive_actions_require_explicit_approval": True,
            "product_source_changes_during_readiness_only": False,
        },
        "execution_claimed": False,
    }
