"""Thin MCP gateway for Intelligent Agent; all workflow logic stays in Brain."""
from __future__ import annotations
import os
from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

mcp=FastMCP("intelligent-agent")
BRAIN_URL=os.environ.get("INTELLIGENT_BRAIN_URL","http://127.0.0.1:8765").rstrip("/")
DEFAULT_PROJECT_ROOT=os.environ.get("INTELLIGENT_PROJECT_ROOT","").strip()
TIMEOUT=float(os.environ.get("INTELLIGENT_BRAIN_TIMEOUT","30"))

async def forward(method: str, path: str, payload: dict[str,Any] | None=None) -> dict[str,Any]:
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT) as client:
            response=await client.request(method,f"{BRAIN_URL}{path}",json=payload)
            response.raise_for_status()
            data=response.json()
            return data if isinstance(data,dict) else {"status":"success","data":data}
    except httpx.HTTPStatusError as exc:
        try: detail=exc.response.json()
        except ValueError: detail={"message":exc.response.text[:2000]}
        return {"status":"error","http_status":exc.response.status_code,"detail":detail}
    except (httpx.HTTPError,ValueError) as exc:
        return {"status":"error","code":"BRAIN_UNAVAILABLE","message":str(exc)}

@mcp.tool()
async def intelligent_brain_status() -> dict[str,Any]:
    """Check Brain API and workflow-controller status."""
    return await forward("GET","/health")

@mcp.tool()
async def submit_task(task: str, project_root: str="") -> dict[str,Any]:
    """Create a task and receive assessment dispatch instructions for all 25 Engineers."""
    if not task.strip(): return {"status":"error","code":"EMPTY_TASK"}
    root=project_root.strip() or DEFAULT_PROJECT_ROOT
    payload={"task":task.strip(),"project_root":root}
    return await forward("POST","/tasks",payload)

@mcp.tool()
async def submit_engineer_assessment(task_id: str, engineer: str, decision: str,
                                     reason: str, scope: str="") -> dict[str,Any]:
    """Record one Engineer's ACCEPT/REJECT assessment; implementation waits for 25/25."""
    return await forward("POST",f"/tasks/{task_id.strip()}/assessments",
        {"engineer":engineer,"decision":decision,"reason":reason,"scope":scope})

@mcp.tool()
async def submit_engineer_result(task_id: str, engineer: str, result: str,
                                 evidence: str) -> dict[str,Any]:
    """Record a domain Engineer's IN_PROGRESS/PASS/FAIL and execution/test evidence."""
    return await forward("POST",f"/tasks/{task_id.strip()}/engineer-results",
        {"engineer":engineer,"result":result,"evidence":evidence})

@mcp.tool()
async def submit_qa_result(task_id: str, engineer: str, result: str,
                           evidence: str, defect_owner: str="") -> dict[str,Any]:
    """Record final QA Automation or QA Testing result and route defects to their owner."""
    return await forward("POST",f"/tasks/{task_id.strip()}/qa-results",
        {"engineer":engineer,"result":result,"evidence":evidence,"defect_owner":defect_owner})

@mcp.tool()
async def get_task_status(task_id: str) -> dict[str,Any]:
    """Retrieve current task assessments, Engineer results, QA gates and overall status."""
    if not task_id.strip(): return {"status":"error","code":"EMPTY_TASK_ID"}
    return await forward("GET",f"/tasks/{task_id.strip()}")

if __name__=="__main__":
    mcp.run(transport="stdio")
