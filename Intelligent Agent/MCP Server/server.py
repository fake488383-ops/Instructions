"""Thin MCP gateway for Intelligent Agent; workflow rules stay in Intelligent Brain."""
import os
from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("intelligent-agent")
BRAIN_URL = os.environ.get("INTELLIGENT_BRAIN_URL", "http://127.0.0.1:8765").rstrip("/")
DEFAULT_PROJECT_ROOT = os.environ.get("INTELLIGENT_PROJECT_ROOT", "").strip()
TIMEOUT = float(os.environ.get("INTELLIGENT_BRAIN_TIMEOUT", "30"))
BRAIN_TOKEN = os.environ.get("INTELLIGENT_BRAIN_API_TOKEN", "").strip()

async def forward(method: str, path: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    try:
        headers = {"Authorization": "Bearer " + BRAIN_TOKEN} if BRAIN_TOKEN else {}
        async with httpx.AsyncClient(timeout=TIMEOUT) as client:
            response = await client.request(method, f"{BRAIN_URL}{path}", json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            return data if isinstance(data, dict) else {"status": "success", "data": data}
    except httpx.HTTPStatusError as exc:
        try:
            detail = exc.response.json()
        except ValueError:
            detail = {"message": exc.response.text[:2000]}
        return {"status": "error", "http_status": exc.response.status_code, "detail": detail}
    except (httpx.HTTPError, ValueError) as exc:
        return {"status": "error", "code": "BRAIN_UNAVAILABLE", "message": str(exc)}

@mcp.tool()
async def intelligent_brain_status() -> dict[str, Any]:
    """Check Brain API health and workflow inventory."""
    return await forward("GET", "/health")

@mcp.tool()
async def create_readiness_plan() -> dict[str, Any]:
    """Start a persisted READINESS_ONLY verification run; does not create a development task."""
    return await forward("POST", "/readiness/plan", {})

@mcp.tool()
async def get_readiness_next() -> dict[str, Any]:
    """Return the next single readiness action or recovery/blocker state."""
    return await forward("GET", "/readiness/next")

@mcp.tool()
async def get_readiness_status() -> dict[str, Any]:
    """Return persisted readiness checks, evidence attempt counts and final gate."""
    return await forward("GET", "/readiness/status")

@mcp.tool()
async def record_runtime_check(check_id: str, result: str, evidence: dict[str, Any]) -> dict[str, Any]:
    """Persist actual host-observed readiness evidence; never marks an unexecuted action PASS."""
    return await forward("POST", "/readiness/checks", {
        "check_id": check_id, "result": result, "evidence": evidence
    })


@mcp.tool()
async def request_tool(
    tool_id: str, package: str, version: str, requested_by: str, reason: str
) -> dict[str, Any]:
    """Ask Intelligent Brain to install a pinned Python package into the shared Tools folder."""
    return await forward("POST", "/tools/requests", {
        "tool_id": tool_id, "package": package, "version": version,
        "requested_by": requested_by, "reason": reason
    })

@mcp.tool()
async def retry_tool_install(request_id: str) -> dict[str, Any]:
    """Retry a previously failed Brain-managed tool installation."""
    return await forward("POST", "/tools/install", {"request_id": request_id})

@mcp.tool()
async def get_tool_registry() -> dict[str, Any]:
    """List centrally installed tools and their shared folder paths."""
    return await forward("GET", "/tools/registry")

@mcp.tool()
async def get_tool_request_status(request_id: str) -> dict[str, Any]:
    """Read the persistent state and installation evidence for one tool request."""
    return await forward("GET", "/tools/requests/" + request_id.strip())

@mcp.tool()
async def submit_task(task: str, project_root: str = "") -> dict[str, Any]:
    """Create a task and receive independent assessment dispatch for all 25 Engineers."""
    if not task.strip():
        return {"status": "error", "code": "EMPTY_TASK"}
    return await forward("POST", "/tasks", {
        "task": task.strip(), "project_root": project_root.strip() or DEFAULT_PROJECT_ROOT
    })

@mcp.tool()
async def submit_engineer_assessment(
    task_id: str, engineer: str, decision: str, reason: str, scope: str = "",
    findings: list[str] | None = None, risks: list[str] | None = None,
    dependencies: list[str] | None = None, recommendations: list[str] | None = None,
    technical_plan: dict[str, Any] | None = None
) -> dict[str, Any]:
    """Record APPLICABLE/REVIEW_ONLY/NOT_APPLICABLE and an Engineer-owned plan."""
    return await forward("POST", f"/tasks/{task_id.strip()}/assessments", {
        "engineer": engineer, "decision": decision, "reason": reason, "scope": scope,
        "findings": findings or [], "risks": risks or [],
        "dependencies": dependencies or [], "recommendations": recommendations or [],
        "technical_plan": technical_plan
    })

@mcp.tool()
async def authorize_engineer_implementation(task_id: str, engineer: str) -> dict[str, Any]:
    """Request per-domain READY_TO_START clearance after plan/dependency coordination."""
    return await forward("POST", f"/tasks/{task_id.strip()}/authorize", {"engineer": engineer})

@mcp.tool()
async def submit_engineer_result(
    task_id: str, engineer: str, result: str, evidence: dict[str, Any]
) -> dict[str, Any]:
    """Record domain Engineer progress/PASS/FAIL with structured execution evidence."""
    return await forward("POST", f"/tasks/{task_id.strip()}/engineer-results", {
        "engineer": engineer, "result": result, "evidence": evidence
    })

@mcp.tool()
async def submit_qa_result(
    task_id: str, engineer: str, result: str, evidence: dict[str, Any],
    defect_owner: str = ""
) -> dict[str, Any]:
    """Record final QA result; FAIL routes to an APPLICABLE domain repair owner."""
    return await forward("POST", f"/tasks/{task_id.strip()}/qa-results", {
        "engineer": engineer, "result": result, "evidence": evidence,
        "defect_owner": defect_owner
    })

@mcp.tool()
async def get_task_report(task_id: str) -> dict[str, Any]:
    """Return the task completion report table and workflow history."""
    if not task_id.strip():
        return {"status": "error", "code": "EMPTY_TASK_ID"}
    return await forward("GET", f"/tasks/{task_id.strip()}/report")

@mcp.tool()
async def get_task_status(task_id: str) -> dict[str, Any]:
    """Retrieve assessments, implementation results, repair owner and QA gates."""
    if not task_id.strip():
        return {"status": "error", "code": "EMPTY_TASK_ID"}
    return await forward("GET", f"/tasks/{task_id.strip()}")

if __name__ == "__main__":
    mcp.run(transport="stdio")
