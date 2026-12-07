"""MCP stdio server exposing the Intelligent System coordination core."""
from __future__ import annotations
import sys
from pathlib import Path

SYSTEM_ROOT = Path(__file__).resolve().parents[1]
if str(SYSTEM_ROOT) not in sys.path:
    sys.path.insert(0, str(SYSTEM_ROOT))

from mcp.server.fastmcp import FastMCP
import intelligent_system as core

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

if __name__ == "__main__":
    mcp.run(transport="stdio")
