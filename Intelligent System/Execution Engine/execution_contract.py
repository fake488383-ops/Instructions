"""Safe execution contract for host AI Agents.

The framework defines work boundaries and evidence requirements. The host Agent
performs actual file edits, terminal commands, builds and runtime checks.
"""
from __future__ import annotations

from typing import Any

ALLOWED_WORK_TYPES = {
    "inspect_project",
    "edit_project_files",
    "run_project_tests",
    "build_project",
    "launch_application",
    "review_security",
    "record_evidence",
}


def build_execution_contract(
    plan: dict[str, Any],
    host_capabilities: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Describe the execution mode without pretending the framework ran work."""
    capabilities = host_capabilities or {}
    native_dispatch = capabilities.get("native_subagents") is True
    packets = plan.get("work_packets", [])
    return {
        "status": "READY" if plan.get("status") in {"READY_FOR_AGENT_REVIEW", "NEEDS_AGENT_REVIEW"} else "BLOCKED",
        "execution_owner": "connected_host_agent",
        "dispatch_mode": "HOST_NATIVE_SUBAGENTS_VERIFIED" if native_dispatch else "ACTIVE_AGENT_COORDINATION",
        "native_subagents_verified": native_dispatch,
        "work_packets": packets,
        "allowed_work_types": sorted(ALLOWED_WORK_TYPES),
        "required_evidence": [
            "changed file paths or review findings",
            "commands actually executed and their exit status",
            "test/build/runtime output where applicable",
            "Engineer self-check and handoff summary",
        ],
        "safety_boundaries": [
            "The MCP service does not execute arbitrary shell commands.",
            "The MCP service does not edit product source files.",
            "Never fabricate Engineer sessions, tool results, test results or evidence.",
            "Require host/user approval where the host environment requires it.",
        ],
    }
