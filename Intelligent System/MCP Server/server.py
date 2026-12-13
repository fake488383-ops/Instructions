"""Intelligent System MCP Server.

Transport: stdio. Exposes the fixed Engineer Team and its executable assessment
foundation. Domain assessment is not equivalent to autonomous implementation.
"""
from __future__ import annotations
import os
import sys
from pathlib import Path
from typing import Any
from mcp.server.fastmcp import FastMCP

SERVER_NAME = "Intelligent System"
PROTOCOL_INTERFACE_VERSION = "0.2.0"
MCP_SERVER_DIR = Path(__file__).resolve().parent
SYSTEM_ROOT = Path(os.environ.get("INTELLIGENT_SYSTEM_ROOT", str(MCP_SERVER_DIR.parent))).expanduser().resolve()
ENGINEERS_DIR = SYSTEM_ROOT / "Engineer Team"
if str(SYSTEM_ROOT) not in sys.path:
    sys.path.insert(0, str(SYSTEM_ROOT))
from EngineerRuntime.team_runner import ENGINEER_ORDER, run_all_assessments

ENGINEER_NAMES = list(ENGINEER_ORDER)
mcp = FastMCP(SERVER_NAME)

def _safe_engineer_readme(engineer_name: str) -> Path:
    if engineer_name not in ENGINEER_NAMES:
        raise ValueError(f"Unknown Engineer role: {engineer_name}")
    candidate=(ENGINEERS_DIR/engineer_name/"README.md").resolve()
    if not candidate.is_relative_to(ENGINEERS_DIR.resolve()):
        raise ValueError("Resolved path is outside the Engineer Team directory.")
    return candidate

@mcp.tool()
def system_status() -> dict[str, Any]:
    """Return MCP and Engineer assessment runtime status."""
    packages_present=sum(1 for name in ENGINEER_NAMES if
        (ENGINEERS_DIR/name/"src").is_dir() and
        (ENGINEERS_DIR/name/"pyproject.toml").is_file())
    return {
        "server":SERVER_NAME,
        "interface_version":PROTOCOL_INTERFACE_VERSION,
        "transport":"stdio",
        "status":"READY",
        "engine_status":"ASSESSMENT_FOUNDATION_AVAILABLE",
        "engineer_team_count":len(ENGINEER_NAMES),
        "engineer_packages_present":packages_present,
        "engineer_team_directory_exists":ENGINEERS_DIR.is_dir(),
        "autonomous_implementation":"NOT_IMPLEMENTED",
        "message":"All 25 domain assessment packages are expected. Full autonomous implementation, tool execution, persistence, recovery and QA execution are not yet operational."
    }

@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Describe implemented and not-yet-implemented capabilities."""
    return {
        "available":["system_status","get_system_capabilities","list_engineers","get_engineer_instructions","run_engineer_assessments"],
        "implemented":["fixed_25_role_registry","individual_python_assessment_packages","domain_signal_assessment","evidence_contract_validation","fixed_order_team_assessment"],
        "not_yet_available":["autonomous_code_implementation","domain_tool_execution","dependency_aware_parallel_orchestration","task_persistence_and_resume","automated_test_execution","manual_ui_testing","recovery_and_rollback"],
        "connection_model":"Compatible IDE AI agents connect directly to this MCP Server using stdio. No secondary adapter server is required."
    }

@mcp.tool()
def list_engineers() -> dict[str, Any]:
    """List the fixed 25-role Engineer Team in canonical order."""
    existing=[name for name in ENGINEER_NAMES if (ENGINEERS_DIR/name/"README.md").is_file()]
    missing=[name for name in ENGINEER_NAMES if name not in existing]
    packages=[name for name in ENGINEER_NAMES if (ENGINEERS_DIR/name/"pyproject.toml").is_file()]
    return {"total":len(ENGINEER_NAMES),"engineers":ENGINEER_NAMES,"profiles_present":existing,"profiles_missing":missing,"executable_packages_present":packages,"executable_package_count":len(packages)}

@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> str:
    """Read an Engineer role's README."""
    try: readme=_safe_engineer_readme(engineer_name)
    except ValueError as exc: return str(exc)
    if not readme.is_file(): return f"Instructions file not found for {engineer_name}."
    return readme.read_text(encoding="utf-8")

@mcp.tool()
def run_engineer_assessments(task: str, changed_files: list[str] | None = None) -> dict[str, Any]:
    """Run all 25 executable domain assessments in the mandatory fixed order."""
    try:
        return run_all_assessments(task, changed_files or [])
    except (ValueError, FileNotFoundError, ImportError) as exc:
        return {"status":"ERROR","error":str(exc)}

if __name__=="__main__":
    mcp.run(transport="stdio")
