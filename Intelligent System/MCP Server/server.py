"""MCP stdio server for Intelligent System coordination."""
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
    """Check local Python core and evidence-store health, not host handshake."""
    return core.health()


@mcp.tool()
def analyze_task_request(request: str, project_context: str = "") -> dict:
    """Suggest task-scoped specialties using transparent keyword fallback analysis."""
    return core.suggest_specialist_roles(request, project_context)


@mcp.tool()
def submit_task(title: str, request: str, acceptance_criteria: list[str] | None = None,
                project_path: str | None = None, project_context: str = "") -> dict:
    """Create task and initial specialist suggestion; host must inspect and refine."""
    return core.create_task(title, request, acceptance_criteria, project_path, project_context)


@mcp.tool()
def submit_specialist_plan(task_id: str, plan: dict) -> dict:
    """Store the connected AI Agent's validated final task-scoped role plan."""
    return core.submit_specialist_plan(task_id, plan)


@mcp.tool()
def record_acceptance_criterion(task_id: str, criterion: str, status: str, summary: str,
                                evidence: list[str] | None = None) -> dict:
    """Record evidence-backed PASS/FAIL/NOT VERIFIED for one declared acceptance criterion."""
    return core.record_acceptance_criterion(task_id, criterion, status, summary, evidence)


@mcp.tool()
def get_task(task_id: str) -> dict:
    """Retrieve task, specialist plan, QA records and status."""
    return core.get_task(task_id)


@mcp.tool()
def list_tasks(limit: int = 20) -> list[dict]:
    """List recent tasks."""
    return core.list_tasks(limit)


@mcp.tool()
def record_qa_result(task_id: str, engineer: str, test_name: str, status: str, summary: str,
                     evidence: list[str] | None = None, severity: str = "Medium", expected: str = "",
                     actual: str = "", command: str = "", metrics: dict | None = None) -> dict:
    """Record an actual test result; this tool does not execute tests."""
    return core.record_result(task_id, engineer, test_name, status, summary, evidence,
                              severity, expected, actual, command, metrics)


@mcp.tool()
def get_agent_feedback(task_id: str) -> list[dict]:
    """Return open QA failures and retest instructions."""
    return core.get_feedback(task_id)


@mcp.tool()
def evaluate_task(task_id: str) -> dict:
    """Summarize latest recorded outcomes; host must assess acceptance coverage."""
    return core.evaluate_task(task_id)


@mcp.tool()
def list_available_tools() -> dict:
    """List approved tools and installed inventory."""
    return tool_manager.list_tools()


@mcp.tool()
def check_tool(name: str) -> dict:
    """Check approved tool installation and availability."""
    return tool_manager.check_tool(name)


@mcp.tool()
def plan_tool_install(name: str) -> dict:
    """Prepare a manual installation plan; automatic QA installs allowlisted tools itself."""
    return tool_manager.plan_install(name)


@mcp.tool()
def install_tool(name: str, approval_token: str, user_approved: bool = False) -> dict:
    """Manually install an approved tool only after explicit user approval."""
    return tool_manager.install_tool(name, approval_token, user_approved)


@mcp.tool()
def run_tool(name: str, arguments: list[str] | None = None,
             working_directory: str | None = None, timeout_seconds: int = 120) -> dict:
    """Run an installed catalogued CLI without a shell."""
    return tool_manager.run_tool(name, arguments, working_directory, timeout_seconds)


@mcp.tool()
def auto_test_project(project_directory: str) -> dict:
    """Automatically install missing approved Python QA tools inside Intelligent System and run relevant checks."""
    return tool_manager.auto_test_project(project_directory)


if __name__ == "__main__":
    mcp.run(transport="stdio")
