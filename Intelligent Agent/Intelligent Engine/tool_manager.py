"""Centralized tool-management policy for Intelligent Agent.

Tool Manager owns managed tool installation, updates, storage, registry, and removal.
Engineers may discover needs, request tools, and use authorized shared installations.
This module defines policy decisions; host operations still require a live adapter.
"""
from __future__ import annotations

from typing import Any

TOOL_MANAGER_ROOT = "Intelligent Agent/Tool Manager"
TOOLS_ROOT = f"{TOOL_MANAGER_ROOT}/Tools"
REGISTRY_ROOT = f"{TOOL_MANAGER_ROOT}/Registry"
INSTALLATION_ROOT = f"{TOOL_MANAGER_ROOT}/Installation"
CONFIGURATION_ROOT = f"{TOOL_MANAGER_ROOT}/Configuration"


def assess_tool_need(
    project_type: str,
    required_checks: list[str],
    *,
    engineer: str | None = None,
    tool_name: str | None = None,
) -> dict[str, Any]:
    """Assess a tool request without claiming installation or host execution."""
    return {
        "project_type": project_type,
        "requesting_engineer": engineer,
        "tool_name": tool_name,
        "required_checks": required_checks,
        "owner": "Tool Manager",
        "managed_roots": {
            "tools": TOOLS_ROOT,
            "registry": REGISTRY_ROOT,
            "installation": INSTALLATION_ROOT,
            "configuration": CONFIGURATION_ROOT,
        },
        "policy": [
            "Check existing host and centrally managed installations before installing",
            "Reuse compatible shared tools and avoid duplicate installations",
            "Engineers may discover, request, and use authorized tools but may not install, update, move, or delete managed tools directly",
            "Tool Manager alone performs managed tool installation, updates, storage, registration, migration, and removal",
            "Validate domain relevance, compatibility, dependencies, security, license, permissions, and sharing scope",
            "Require Owner approval for paid subscriptions, license purchases, credentials, and high-risk or system-wide changes unless already explicitly authorized",
            "Track actual install scope/path, version, consumers, dependencies, last-used time, status, and verification evidence",
            "Before removal, verify no active task, consumer, dependency, or mandatory QA baseline requires the tool",
            "Do not claim a tool is installed or verified without live host evidence",
            "Never bypass host permissions or security controls",
        ],
        "status": "ASSESSMENT_REQUIRED",
    }


def may_remove_tool(
    *,
    active_consumers: int,
    active_tasks: int,
    mandatory_baseline: bool,
    dependencies_present: bool,
) -> bool:
    """Only Tool Manager may remove tools, and only when no protected use remains."""
    return (
        active_consumers == 0
        and active_tasks == 0
        and not mandatory_baseline
        and not dependencies_present
    )
