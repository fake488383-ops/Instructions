"""Project-aware tool discovery and installation decision policy."""
from __future__ import annotations

from typing import Any


def assess_tool_need(project_type: str, required_checks: list[str]) -> dict[str, Any]:
    return {
        "project_type": project_type,
        "required_checks": required_checks,
        "policy": [
            "Inspect existing project configuration and installed tools first",
            "Prefer tools already used by the project",
            "Install only missing, relevant, compatible tools",
            "Prefer project-local or isolated environments",
            "Record tool version, install command, result, and evidence",
            "Never bypass host permissions or security controls",
        ],
        "status": "ASSESSMENT_REQUIRED",
    }
