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

RECOVERABLE_RESULTS = {"FAIL", "BLOCKED"}
VALID_RESULTS = {"PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}

SYSTEM_CHECK_IDS = {
    "brain_plan_generation_no_execution", "mcp_live_connection",
    "workspace_environment", "brain_runtime", "internal_verification",
    "brain_autonomous_evolution", "engineer_profiles", "engineer_team_activation",
    "tool_management", "file_ownership_cleanliness", "qa_automation",
}
PROJECT_CHECK_IDS = {"qa_testing_build"}


def _route_failure(item: dict) -> dict:
    """Separate accountable repair ownership from the host actor that executes changes."""
    check_id = item["check_id"]
    explicit_scope = str(item.get("failure_scope", "")).upper()
    evidence = item.get("latest_evidence", {})
    proven_external = (
        item.get("result") == "BLOCKED"
        and isinstance(evidence, dict)
        and evidence.get("external_blocker_proven") is True
    )
    if proven_external or explicit_scope == "EXTERNAL":
        return {"scope": "EXTERNAL_BLOCKER", "repair_owner": "Intelligent Brain",
                "execution_actor": None, "execution_allowed": False}
    if explicit_scope == "PROJECT" or check_id in PROJECT_CHECK_IDS or check_id.startswith(("project_", "product_")):
        return {"scope": "PROJECT_DOMAIN",
                "repair_owner": item.get("responsible_engineer") or item["owner"],
                "execution_actor": "Connected IDE AI Agent", "execution_allowed": True}
    if explicit_scope == "SYSTEM" or check_id in SYSTEM_CHECK_IDS or item.get("owner") == "Intelligent Brain":
        return {"scope": "INTELLIGENT_AGENT_SYSTEM", "repair_owner": "Intelligent Brain",
                "execution_actor": "Connected IDE AI Agent", "execution_allowed": True}
    return {"scope": "UNCLASSIFIED_REQUIRES_BRAIN_TRIAGE", "repair_owner": "Intelligent Brain",
            "execution_actor": "Connected IDE AI Agent", "execution_allowed": True,
            "reported_owner": item["owner"]}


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
        route = _route_failure(item)
        scope = route["scope"]
        classification = "EXTERNAL_BLOCKER" if scope == "EXTERNAL_BLOCKER" else "RECOVERABLE_FAILURE"
        if classification == "EXTERNAL_BLOCKER":
            next_steps = [
                "Preserve the checkpoint and exact evidence proving the external blocker.",
                "State the missing credential, permission, administrator authority, hardware, external service or host capability.",
                "Resume this workflow from the same checkpoint after the external dependency is restored.",
            ]
        elif scope == "PROJECT_DOMAIN":
            next_steps = [
                "Collect failing commands, exit codes, logs, reproduction details and affected project paths.",
                "Route the defect to the exact responsible Domain Engineer; Brain must not implement the product fix.",
                "The Domain Engineer repairs only its own domain and runs its focused self-tests.",
                "Run targeted/regression tests and independent QA Automation and QA Testing where applicable.",
                "Persist fresh evidence and return to Intelligent Brain for re-audit.",
            ]
        else:
            next_steps = [
                "Collect failing commands, exit codes, MCP/Brain logs, process state and reproduction evidence.",
                "Intelligent Brain owns diagnosis, repair decisions, recovery coordination and re-audit for this system/framework failure.",
                "The connected IDE AI Agent performs authorized host-side configuration, file, process and command operations; MCP remains a passive gateway.",
                "If MCP is disconnected, use only an already available authorized local/host channel to restore it. If Brain is down, use restricted bootstrap recovery, then hand control back to Brain for verification.",
                "Run focused system self-tests, targeted retests, relevant regression tests and independent QA where applicable.",
                "Persist fresh evidence and request the next Brain checkpoint.",
            ]
        execution_allowed = route["execution_allowed"]
        plans.append({
            "check_id": item["check_id"],
            "owner": route["repair_owner"],
            "reported_owner": item["owner"],
            "repair_owner": route["repair_owner"],
            "execution_actor": route["execution_actor"],
            "failure_scope": scope,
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
            "pause_only_when": "Evidence explicitly proves a missing external authority, credential, permission, host capability, hardware or service; an ordinary MCP/activation failure remains recoverable.",
            "no_progress_detection": "Compare failure signatures and require a changed diagnosis or repair strategy after an unsuccessful attempt.",
        },
        "safety": {
            "brain_owns_system_recovery": True,
            "domain_engineers_own_project_defects": True,
            "brain_decides_and_audits": True,
            "connected_ide_agent_executes_host_actions": True,
            "mcp_is_gateway_only": True,
            "protected_files": ["AGENTS.md"],
            "destructive_actions_require_explicit_approval": True,
            "product_source_changes_during_readiness_only": False,
        },
        "execution_claimed": False,
    }
