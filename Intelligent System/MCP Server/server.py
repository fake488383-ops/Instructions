"""MCP stdio server exposing the Intelligent System coordination core."""
from __future__ import annotations
import sys
from pathlib import Path

SYSTEM_ROOT = Path(__file__).resolve().parents[1]
if str(SYSTEM_ROOT) not in sys.path:
    sys.path.insert(0, str(SYSTEM_ROOT))

from mcp.server.fastmcp import FastMCP
import intelligent_system as core
import tool_manager

mcp = FastMCP("Intelligent System")

@mcp.tool()
def system_health() -> dict:
    """Check local Python core and evidence-store health. Does not assert host handshake."""
    return core.health()

@mcp.tool()
def submit_task(title: str, request: str, acceptance_criteria: list[str] | None = None,
                project_path: str | None = None) -> dict:
    """Create a task plan and QA checklist. The host AI Agent performs project work."""
    return core.create_task(title, request, acceptance_criteria, project_path)

@mcp.tool()
def get_task(task_id: str) -> dict:
    """Retrieve a task, its plan, QA records and current status."""
    return core.get_task(task_id)

@mcp.tool()
def list_tasks(limit: int = 20) -> list[dict]:
    """List recent Intelligent System tasks."""
    return core.list_tasks(limit)

@mcp.tool()
def record_qa_result(task_id: str, engineer: str, test_name: str, status: str,
                     summary: str, evidence: list[str] | None = None,
                     severity: str = "Medium", expected: str = "", actual: str = "",
                     command: str = "", metrics: dict | None = None) -> dict:
    """Record a real test result supplied by the host; this tool does not execute tests."""
    return core.record_result(task_id, engineer, test_name, status, summary, evidence,
                              severity, expected, actual, command, metrics)

@mcp.tool()
def get_agent_feedback(task_id: str) -> list[dict]:
    """Return actionable failures and retest instructions for the host AI Agent."""
    return core.get_feedback(task_id)

@mcp.tool()
def evaluate_task(task_id: str) -> dict:
    """Summarize recorded outcomes. Review acceptance-criteria coverage before completion."""
    return core.evaluate_task(task_id)

import tool_manager

@mcp.tool()
def list_available_tools() -> dict:
    """List approved tools and the installed tool inventory."""
    return tool_manager.list_tools()

@mcp.tool()
def check_tool(name: str) -> dict:
    """Check installation, import and CLI availability of an approved tool."""
    return tool_manager.check_tool(name)

@mcp.tool()
def plan_tool_install(name: str) -> dict:
    """Prepare an installation plan and approval token without installing."""
    return tool_manager.plan_install(name)

@mcp.tool()
def install_tool(name: str, approval_token: str, user_approved: bool = False) -> dict:
    """Install an approved tool into the isolated environment after user approval."""
    return tool_manager.install_tool(name, approval_token, user_approved)

@mcp.tool()
def run_tool(name: str, arguments: list[str] | None = None,
             working_directory: str | None = None, timeout_seconds: int = 120) -> dict:
    """Run an installed catalogued CLI tool without a shell."""
    return tool_manager.run_tool(name, arguments, working_directory, timeout_seconds)

if __name__ == "__main__":
    mcp.run(transport="stdio")
