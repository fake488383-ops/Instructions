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
    """Verify Brain health and automatically hand off to READINESS_ONLY on first live invocation."""
    health = await forward("GET", "/health")
    if health.get("status") not in ("healthy", "success"):
        return {"status": "error", "health": health, "readiness_handoff": "NOT_STARTED"}
    handoff = await forward("POST", "/readiness/ensure", {})
    if handoff.get("status") == "error":
        return {"status": "error", "health": health, "readiness_handoff": handoff}
    return {"status": "success", "health": health, "readiness_handoff": handoff}

@mcp.tool()
async def get_evolution_status() -> dict[str, Any]:
    """Return active Brain capabilities and pending self-evolution requests."""
    return await forward("GET", "/evolution/status")

@mcp.tool()
async def discover_brain_capability_gaps(signals: list[dict[str, Any]]) -> dict[str, Any]:
    """Analyze evidence-backed signals for missing or improvable Brain capabilities."""
    return await forward("POST", "/evolution/discover", {"signals": signals})

@mcp.tool()
async def propose_brain_capability(
    name: str, rationale: str, expected_behavior: str, owner: str,
    planned_files: list[str], acceptance_checks: list[str], evidence_refs: list[str],
    risk_level: str = "LOW"
) -> dict[str, Any]:
    """Persist a Brain capability proposal; does not begin implementation."""
    return await forward("POST", "/evolution/proposals", {
        "name": name, "rationale": rationale, "expected_behavior": expected_behavior,
        "owner": owner, "planned_files": planned_files,
        "acceptance_checks": acceptance_checks, "evidence_refs": evidence_refs,
        "risk_level": risk_level
    })

@mcp.tool()
async def record_brain_evolution_assessments(request_id: str, assessments: list[dict[str, Any]]) -> dict[str, Any]:
    """Record exactly 25 independent Engineer assessments before any evolution implementation."""
    return await forward("POST", "/evolution/assessments", {
        "request_id": request_id, "assessments": assessments
    })

@mcp.tool()
async def approve_high_risk_brain_evolution(request_id: str, approval_ref: str) -> dict[str, Any]:
    """Release a HIGH/CRITICAL evolution request only with explicit approval evidence."""
    return await forward("POST", "/evolution/approve-high-risk", {
        "request_id": request_id, "approval_ref": approval_ref
    })


@mcp.tool()
async def mark_brain_evolution_implementation_started(request_id: str, execution_ref: str) -> dict[str, Any]:
    """Record the connected IDE Agent execution reference after the 25/25 gate."""
    return await forward("POST", "/evolution/implementation-started", {
        "request_id": request_id, "execution_ref": execution_ref
    })

@mcp.tool()
async def submit_brain_evolution_validation(request_id: str, evidence: dict[str, Any]) -> dict[str, Any]:
    """Submit actual focused-test and regression evidence for a Brain capability change."""
    return await forward("POST", "/evolution/validation", {
        "request_id": request_id, "evidence": evidence
    })

@mcp.tool()
async def submit_brain_evolution_qa(
    request_id: str, engineer: str, result: str, evidence: dict[str, Any]
) -> dict[str, Any]:
    """Record independent QA Automation or QA Testing result for a capability change."""
    return await forward("POST", "/evolution/qa", {
        "request_id": request_id, "engineer": engineer, "result": result, "evidence": evidence
    })

@mcp.tool()
async def integrate_brain_capability(request_id: str, manifest: dict[str, Any]) -> dict[str, Any]:
    """Register a capability only after focused validation and both independent QA PASS results."""
    return await forward("POST", "/evolution/integrate", {
        "request_id": request_id, "manifest": manifest
    })

@mcp.tool()
async def rollback_brain_capability(request_id: str, evidence: dict[str, Any]) -> dict[str, Any]:
    """Record a verified rollback for a failed or regressed Brain capability."""
    return await forward("POST", "/evolution/rollback", {
        "request_id": request_id, "evidence": evidence
    })

@mcp.tool()
async def invoke_brain_capability(name: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
    """Invoke an ACTIVE Brain capability only after module identity and source-hash verification."""
    return await forward("POST", "/evolution/invoke", {
        "name": name, "arguments": arguments or {}
    })


@mcp.tool()
async def get_brain_evolution_request(request_id: str) -> dict[str, Any]:
    """Retrieve a persisted Brain capability evolution request and its evidence."""
    return await forward("GET", "/evolution/requests/" + request_id.strip())


@mcp.tool()
async def create_readiness_plan() -> dict[str, Any]:
    """Start a persisted READINESS_ONLY verification run; does not create a development task."""
    return await forward("POST", "/readiness/plan", {})

@mcp.tool()
async def get_readiness_next() -> dict[str, Any]:
    """Return all dependency-ready actions in the next parallel wave, including Engineer-discovered domain checks."""
    return await forward("GET", "/readiness/next")

@mcp.tool()
async def reuse_readiness_cache(
    check_id: str, source_revision: str, environment_fingerprint: str
) -> dict[str, Any]:
    """Reuse only exact-revision and exact-environment Engineer profile inventory evidence."""
    return await forward("POST", "/readiness/cache/reuse", {
        "check_id": check_id,
        "source_revision": source_revision,
        "environment_fingerprint": environment_fingerprint,
    })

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
    """Validate and record a pinned package request; returns a Kilo Code host-install contract."""
    return await forward("POST", "/tools/requests", {
        "tool_id": tool_id, "package": package, "version": version,
        "requested_by": requested_by, "reason": reason
    })

@mcp.tool()
async def retry_tool_install(request_id: str) -> dict[str, Any]:
    """Return a fresh host-install contract for a failed or pending tool request."""
    return await forward("POST", "/tools/install", {"request_id": request_id})

@mcp.tool()
async def submit_tool_install_result(
    request_id: str, result: str, evidence: dict[str, Any]
) -> dict[str, Any]:
    """Submit Kilo Code actual installation, version and invocation evidence."""
    return await forward("POST", "/tools/install-results", {
        "request_id": request_id, "result": result, "evidence": evidence
    })


@mcp.tool()
async def record_tool_usage(tool_id: str, used_by: str, task_id: str = "") -> dict[str, Any]:
    """Record actual use so Brain can enforce its 30-day inactivity lifecycle."""
    return await forward("POST", "/tools/usage", {"tool_id": tool_id, "used_by": used_by, "task_id": task_id})

@mcp.tool()
async def get_tool_cleanup_plan() -> dict[str, Any]:
    """Run Brain-owned 30-day inactivity cleanup and return removed/retained tool results."""
    return await forward("POST", "/tools/cleanup/plan", {})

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
    defect_owner: str = "", defect_scope: str = "PROJECT"
) -> dict[str, Any]:
    """Record final QA result; PROJECT routes to its Domain Engineer, SYSTEM to Brain recovery."""
    return await forward("POST", f"/tasks/{task_id.strip()}/qa-results", {
        "engineer": engineer, "result": result, "evidence": evidence,
        "defect_owner": defect_owner, "defect_scope": defect_scope
    })

@mcp.tool()
async def submit_system_recovery_result(
    task_id: str, result: str, evidence: dict[str, Any]
) -> dict[str, Any]:
    """Record actual host-executed progress/result for a Brain-owned infrastructure recovery."""
    return await forward("POST", f"/tasks/{task_id.strip()}/system-recovery-results", {
        "result": result, "evidence": evidence
    })

@mcp.tool()
async def get_task_report(task_id: str) -> dict[str, Any]:
    """Return Task Final Report data and consolidated Engineer, QA, execution, problem and repair evidence."""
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
