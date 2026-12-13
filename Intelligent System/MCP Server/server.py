"""Intelligent System MCP Server.

Transport: stdio
Purpose: expose the Intelligent System interface to compatible IDE AI agents.
The current repository contains the interface and Engineer Team directory; the
Intelligent Engine execution workflow is not implemented yet.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

SERVER_NAME = "Intelligent System"
PROTOCOL_INTERFACE_VERSION = "0.1.0"

MCP_SERVER_DIR = Path(__file__).resolve().parent
SYSTEM_ROOT = Path(
    os.environ.get("INTELLIGENT_SYSTEM_ROOT", str(MCP_SERVER_DIR.parent))
).expanduser().resolve()
ENGINEERS_DIR = SYSTEM_ROOT / "Engineer Team"

ENGINEER_NAMES = [
    "AI-ML Engineer",
    "Architecture Engineer",
    "Backend Engineer",
    "Blockchain Engineer",
    "Cross-Platform Engineer",
    "Database Engineer",
    "DevOps Engineer",
    "Digital Twin Engineer",
    "Frontend Engineer",
    "Geospatial Systems Engineer",
    "Governance Engineer",
    "Knowledge Engineer",
    "Networking Engineer",
    "Observability Engineer",
    "Performance Engineer",
    "Privacy Engineer",
    "Quantum Computing Engineer",
    "Release Engineer",
    "Reliability Engineer",
    "Robotics Engineer",
    "Security Engineer",
    "Sustaining Engineer",
    "UI-UX Engineer",
    "QA Automation Engineer",
    "QA Testing Engineer",
]

mcp = FastMCP(SERVER_NAME)


def _safe_engineer_readme(engineer_name: str) -> Path:
    """Resolve an Engineer README without allowing path traversal."""
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError(f"Unknown Engineer role: {engineer_name}")
    candidate = (ENGINEERS_DIR / engineer_name / "README.md").resolve()
    if not candidate.is_relative_to(ENGINEERS_DIR.resolve()):
        raise ValueError("Resolved path is outside the Engineer Team directory.")
    return candidate


@mcp.tool()
def system_status() -> dict[str, Any]:
    """Return MCP transport and Intelligent Engine implementation status."""
    return {
        "server": SERVER_NAME,
        "interface_version": PROTOCOL_INTERFACE_VERSION,
        "transport": "stdio",
        "status": "READY",
        "engine_status": "NOT_IMPLEMENTED",
        "engineer_team_count": len(ENGINEER_NAMES),
        "engineer_team_directory_exists": ENGINEERS_DIR.is_dir(),
        "message": (
            "The MCP interface is available. Task planning, orchestration, "
            "execution, persistence, and recovery must be implemented in "
            "Intelligent Engine before autonomous workflows can be reported READY."
        ),
    }


@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Describe the capabilities currently exposed by this MCP server."""
    return {
        "available": [
            "system_status",
            "get_system_capabilities",
            "list_engineers",
            "get_engineer_instructions",
        ],
        "not_yet_available": [
            "autonomous_task_planning",
            "engineer_task_orchestration",
            "agent_execution_control",
            "task_persistence_and_resume",
            "automated_qa_and_manual_qa_workflow",
            "recovery_and_rollback",
        ],
        "connection_model": (
            "Compatible IDE AI agents connect directly to this MCP Server "
            "using stdio. No secondary adapter server is required."
        ),
    }


@mcp.tool()
def list_engineers() -> dict[str, Any]:
    """List the fixed 25-role Engineer Team in its canonical order."""
    existing = [
        name for name in ENGINEER_NAMES
        if (ENGINEERS_DIR / name / "README.md").is_file()
    ]
    missing = [name for name in ENGINEER_NAMES if name not in existing]
    return {
        "total": len(ENGINEER_NAMES),
        "engineers": ENGINEER_NAMES,
        "profiles_present": existing,
        "profiles_missing": missing,
    }


@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> str:
    """Read an Engineer role's README from the repository."""
    try:
        readme = _safe_engineer_readme(engineer_name)
    except ValueError as exc:
        return str(exc)

    if not readme.is_file():
        return f"Instructions file not found for {engineer_name}."
    return readme.read_text(encoding="utf-8")


if __name__ == "__main__":
    # MCP stdio transport: stdout is reserved for protocol messages.
    mcp.run(transport="stdio")
