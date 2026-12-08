"""MCP stdio server for Intelligent System coordination."""
from __future__ import annotations
import sys
from pathlib import Path

SYSTEM_ROOT = Path(__file__).resolve().parents[1]
CORE_ROOT = SYSTEM_ROOT / "Core"
ADAPTER_ROOT = SYSTEM_ROOT / "Adapters"
GOVERNANCE_ROOT = SYSTEM_ROOT / "Governance"
TOOL_MANAGER_ROOT = SYSTEM_ROOT / "Tool Manager"
for import_root in (CORE_ROOT, ADAPTER_ROOT, GOVERNANCE_ROOT, TOOL_MANAGER_ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))

from mcp.server.fastmcp import FastMCP
import intelligent_system as core
import tool_manager
import development_readiness as readiness
import adapter_manager
import governance
import agent_runtime

mcp = FastMCP("Intelligent System")

@mcp.tool()
def initialize_development(project_directory: str) -> dict:
    """Initialize the framework and verify readiness without running project tests or builds."""
    return readiness.initialize_development(project_directory)

@mcp.tool()
def run_framework_self_audit() -> dict:
    """Run framework-owned health checks and MCP integration tests; never run target-project QA."""
    return readiness.run_framework_self_audit()


@mcp.tool()
def supervisor_readiness_check(project_directory: str, agent_id: str) -> dict:
    """Verify this live MCP invocation, framework startup, registered host and required host capabilities."""
    startup = readiness.initialize_development(project_directory)
    profile = adapter_manager.get_agent(agent_id)
    audit = startup.get("framework_self_audit", {})
    gate = governance.evaluate_startup(audit, profile)
    project_tool_plan = (tool_manager.plan_project_tools(project_directory)
                         if Path(project_directory).expanduser().is_dir()
                         else {"status": "NOT VERIFIED", "profile": {}, "managed_python_tools": [],
                               "host_managed_tools": [], "recommended_checks": []})
    required_capabilities = {"mcp_tools", "project_read", "project_write", "terminal"}
    technologies = set(project_tool_plan.get("profile", {}).get("technologies", []))
    markers = set(project_tool_plan.get("profile", {}).get("markers", []))
    if "cpp" in technologies or "Qt6" in markers:
        required_capabilities.add("native_build")
    if "web" in technologies:
        required_capabilities.add("browser")
    verified = set(profile.get("verified_capabilities", []))
    missing = sorted(required_capabilities - verified)
    checks = {
        "live_mcp_invocation": {"status": "PASS", "detail": "This supervisor tool was successfully invoked through the active MCP connection."},
        "framework_startup": {"status": "PASS" if startup.get("status") == "READY_FOR_DEVELOPMENT" else "FAIL",
                              "detail": startup.get("status"), "blocking": startup.get("checks", {})},
        "registered_agent": {"status": "PASS" if profile.get("status") == "CONNECTED" else "FAIL",
                             "agent_id": agent_id, "profile_status": profile.get("status", "NOT_REGISTERED")},
        "startup_governance": {"status": "PASS" if gate.get("status") == "READY" else "FAIL", "result": gate},
        "required_host_capabilities": {"status": "PASS" if not missing else "NOT VERIFIED",
                                       "required": sorted(required_capabilities), "missing": missing,
                                       "verified": sorted(verified)},
        "project_tool_plan": {"status": project_tool_plan.get("status", "NOT VERIFIED"),
                              "managed_python_tools": project_tool_plan.get("managed_python_tools", []),
                              "host_managed_tools": project_tool_plan.get("host_managed_tools", []),
                              "recommended_checks": project_tool_plan.get("recommended_checks", []),
                              "install_performed": False},
    }
    ready = all(item["status"] == "PASS" for item in checks.values())
    return {
        "status": "READY_FOR_DEVELOPMENT" if ready else "REPAIR_REQUIRED",
        "checks": checks,
        "next_actions": [] if ready else [
            "Repair framework self-audit failures and invoke supervisor_readiness_check again.",
            "If the agent profile is missing or stale, register it again with truthful MCP connection evidence.",
            "Verify project_read, project_write and terminal with harmless host-side probes; also verify native_build for C++/Qt projects and browser for web projects when listed as required. Register capability-specific evidence.",
            "Inspect project_tool_plan and verify each project-required host-managed toolchain using real version/build-tool probes. Install only reviewed/allowlisted managed QA tools when the actual development task requires them and policy permits.",
            "Do not claim readiness while any required check is FAIL or NOT VERIFIED.",
        ],
        "limitations": [
            "A successful tool invocation proves this MCP client reached the server now; it cannot force a disconnected host to reconnect itself.",
            "Host permissions and provider approval prompts remain controlled by the host/user and cannot be bypassed.",
        ],
    }


@mcp.tool()
def bootstrap_agent_session(project_directory: str, agent_id: str, display_name: str,
                            capabilities: list[str],
                            connection_evidence: list[str] | None = None,
                            capability_evidence: dict[str, str | list[str]] | None = None) -> dict:
    """Finalize bootstrap; this successful MCP tool invocation is direct transport evidence."""
    if not isinstance(capabilities, list) or not all(isinstance(item, str) for item in capabilities):
        raise ValueError("capabilities must be a list of strings")
    effective_capabilities = list(dict.fromkeys([*capabilities, "mcp_tools"]))
    if connection_evidence is not None and (
            not isinstance(connection_evidence, list)
            or not all(isinstance(item, str) and item.strip() for item in connection_evidence)):
        raise ValueError("connection_evidence must be a list of non-empty strings")
    if capability_evidence is not None and not isinstance(capability_evidence, dict):
        raise ValueError("capability_evidence must be an object")

    # A tool handler can only reach this point after the active MCP client has
    # delivered the call. Do not make the host agent redundantly assert mcp_connected.
    live_connection_evidence = list(connection_evidence or [])
    live_connection_evidence.append(
        "bootstrap_agent_session was successfully invoked through the active Intelligent System MCP transport."
    )
    verified_evidence = dict(capability_evidence or {})
    if "mcp_tools" not in verified_evidence:
        verified_evidence["mcp_tools"] = [
            "The active MCP client successfully invoked bootstrap_agent_session; the framework tool is callable."
        ]

    registration = adapter_manager.register_agent(
        agent_id, display_name, effective_capabilities, True, live_connection_evidence, verified_evidence
    )
    readiness_result = supervisor_readiness_check(project_directory, registration["agent_id"])
    return {
        "status": readiness_result["status"],
        "bootstrap": "FIRST_RUN_BOOTSTRAP",
        "registration": registration,
        "readiness": readiness_result,
        "repair_policy": {
            "mode": "AUTONOMOUS_REPAIR_UNTIL_READY",
            "required_when": "REPAIR_REQUIRED",
            "loop": [
                "Inspect every failed check and full test output; identify the root cause.",
                "Assign the relevant framework specialist role and make a concrete safe repair.",
                "Run the affected test, then the complete framework self-test suite.",
                "If still failing, inspect fresh evidence and choose a materially different repair strategy.",
                "Refresh only affected host probes and invoke bootstrap_agent_session again.",
                "Continue until the live status is READY_FOR_DEVELOPMENT."
            ],
            "do_not": [
                "Do not ask the user to repeat Follow AGENTS.md for locally actionable failures.",
                "Do not generate a final Task Final Report while repair work remains.",
                "Do not weaken, skip, delete or mock away valid tests to force PASS.",
                "Do not repeat an unchanged repair attempt or fabricate evidence.",
                "Do not ask the user to choose whether to continue, stop, repair, or start development when an actionable internal issue remains.",
                "The host agent must independently choose and revise repair strategies, implementation, and verification steps; routine safe code revisions do not require user approval.",
                "Do not offer decision menus, request another prompt, or manually declare readiness. Produce the final report only after live bootstrap and Governance PASS."
            ],
            "external_stop_conditions": [
                "Explicit user approval or credential is required.",
                "A required host permission or capability is denied/unavailable.",
                "MCP transport is genuinely unavailable.",
                "Provider quota or an external service blocks further execution."
            ],
            "retry_policy": "No arbitrary small retry cap for actionable failures; track attempts, detect no-progress cycles and change strategy. Never bypass security or loop unchanged."
        },
        "instruction": (
            "REPAIR_REQUIRED is not completion. You own the engineering decisions: independently choose and revise the "
            "diagnosis, implementation, test execution and recovery strategy. Execute the repair_policy loop autonomously, "
            "keep intermediate failures inside this task, and call bootstrap_agent_session again with fresh evidence. "
            "Never ask the user to choose continue/stop/repair/development, approve routine safe revisions, or repeat the "
            "prompt. Do not offer decision menus or produce the final report until live READY_FOR_DEVELOPMENT and "
            "Governance PASS. Stop only for a proven external blocker with exact evidence; never weaken valid tests or "
            "fabricate evidence."
        ),
    }

@mcp.tool()
def register_agent_adapter(agent_id: str, display_name: str, capabilities: list[str],
                           mcp_connected: bool, evidence: list[str] | None = None,
                           capability_evidence: dict[str, str | list[str]] | None = None) -> dict:
    """Register host identity and evidence-verified capabilities; never trust capability labels alone."""
    return adapter_manager.register_agent(agent_id, display_name, capabilities, mcp_connected,
                                          evidence, capability_evidence)

@mcp.tool()
def get_agent_adapter(agent_id: str) -> dict:
    """Retrieve a registered host-agent adapter profile."""
    return adapter_manager.get_agent(agent_id)

@mcp.tool()
def list_agent_adapters() -> dict:
    """List dynamically registered host-agent adapter profiles."""
    return adapter_manager.list_agents()

@mcp.tool()
def governance_startup_check() -> dict:
    """Evaluate framework audit and current host-agent adapter connection."""
    audit = readiness.run_framework_self_audit()
    agents = adapter_manager.list_agents().get("agents", [])
    connected = next((a for a in reversed(agents) if a.get("mcp_connected") is True), None)
    return governance.evaluate_startup(audit, connected)

@mcp.tool()
def governance_task_check(task_id: str) -> dict:
    """Evaluate recorded task acceptance criteria and QA evidence."""
    return governance.evaluate_task_evidence(core.get_task(task_id))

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

@mcp.tool()
def detect_project_technologies(project_directory: str) -> dict:
    """Detect project languages, build markers and Qt presence without installing tools."""
    return tool_manager.detect_project_technologies(project_directory)

@mcp.tool()
def plan_project_tools(project_directory: str) -> dict:
    """Select applicable managed and host-native tools for the detected project stack."""
    return tool_manager.plan_project_tools(project_directory)

@mcp.tool()
def tool_health_report() -> dict:
    """Check Tool Manager environment, inventory and history health."""
    return tool_manager.tool_health_report()

@mcp.tool()
def resource_snapshot() -> dict:
    """Return best-effort CPU, RAM and disk metrics; unavailable metrics remain explicit."""
    return tool_manager.resource_snapshot()

@mcp.tool()
def learning_summary(limit: int = 100) -> dict:
    """Summarize recorded QA outcomes to suggest regression focus without changing policy."""
    return tool_manager.learning_summary(limit)

@mcp.tool()
def recovery_guidance(test_result: dict) -> dict:
    """Generate actionable recovery steps from observed failed QA checks."""
    return tool_manager.recovery_guidance(test_result)


@mcp.tool()
def start_agent_runtime(task_id: str, agent_id: str, capabilities: list[str] | None = None) -> dict:
    """Start dependency-aware execution for a task with a host-reviewed specialist plan."""
    return agent_runtime.start_run(task_id, agent_id, capabilities)

@mcp.tool()
def start_professional_workflow(task_id: str, agent_id: str, specialist_plan: dict) -> dict:
    """Validate the host-reviewed specialist plan, store it and start the professional workflow."""
    plan = core.submit_specialist_plan(task_id, specialist_plan)
    if plan.get("status") != "HOST_PLAN_SUBMITTED":
        return {"status": "BLOCKED", "reason": "The specialist plan was not accepted.", "plan": plan}
    result = agent_runtime.start_run(task_id, agent_id)
    return {"workflow": "PROFESSIONAL_DEVELOPMENT", "plan_status": plan["status"], "runtime": result}


@mcp.tool()
def next_runtime_action(run_id: str) -> dict:
    """Get the next dependency-ready action; keep polling while the run remains active."""
    return agent_runtime.next_action(run_id)

@mcp.tool()
def report_runtime_action(run_id: str, action_id: str, status: str, summary: str,
                          evidence: list[str] | None = None, output: dict | None = None) -> dict:
    """Record observed action outcome; actionable failures schedule persistent repair/retest cycles."""
    return agent_runtime.report_action(run_id, action_id, status, summary, evidence, output)

@mcp.tool()
def get_runtime_status(run_id: str) -> dict:
    """Retrieve execution state, action counts and current action."""
    return agent_runtime.runtime_status(run_id)

@mcp.tool()
def finalize_runtime_run(run_id: str) -> dict:
    """Finalize only after every planned action and task evidence pass Governance."""
    return agent_runtime.finalize_run(run_id)

@mcp.tool()
def cancel_runtime_run(run_id: str, reason: str) -> dict:
    """Cancel an active runtime run with an auditable reason."""
    return agent_runtime.cancel_run(run_id, reason)

if __name__ == "__main__":
    mcp.run(transport="stdio")
