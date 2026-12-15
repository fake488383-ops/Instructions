"""Centralized tool-management policy for Intelligent Agent.

Tool Manager is a passive folder/reference only; it performs no work.
Engineers and Intelligent Engine perform all tool discovery, installation, verification, usage tracking, updates, and deletion through the connected host agent.
This module contains Intelligent Engine-side policy helpers only; host operations require a live adapter.
"""
from __future__ import annotations

from typing import Any

TOOL_MANAGER_ROOT = "Intelligent Agent/Tool Manager"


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
        "owner": "Intelligent Engine / requesting Engineer",
        "tool_manager_role": "passive shared folder and reference only",
        "managed_root": TOOL_MANAGER_ROOT,
        "policy": [
            "Check existing host and centrally managed installations before installing",
            "Reuse compatible shared tools and avoid duplicate installations",
            "Engineers check Tool Manager first and may install missing domain tools when needed, subject to permissions and safeguards",
            "Intelligent Engine may perform or coordinate discovery, installation, verification, usage review, updates, and deletion",
            "Tool Manager is a passive folder; it never performs actions or runs as a service",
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
    """Intelligent Engine may authorize removal only when no protected use remains."""
    return (
        active_consumers == 0
        and active_tasks == 0
        and not mandatory_baseline
        and not dependencies_present
    )
