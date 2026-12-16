"""Domain Engineer runtime: consumes actual execution evidence from the connected MCP client."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load(filename):
    return json.loads((ROOT / filename).read_text(encoding="utf-8"))


def run_task(task, execution_result, approval_provider=None):
    """Validate a result produced through direct MCP host tools; no Agent Adapter exists."""
    permissions = _load("permissions.json")
    capabilities = _load("capabilities.json")
    config = _load("configuration.json")
    if not config.get("enabled", False):
        raise RuntimeError("Engineer is disabled")
    if not isinstance(task, dict) or not task.get("task_id") or not task.get("prompt"):
        raise ValueError("task must include task_id and prompt")
    if not isinstance(execution_result, dict):
        raise RuntimeError("No structured result from direct MCP host-tool execution; no work can be marked complete")
    try:
        from .decision_engine import build_assessment_request
        from .execution import execute
        from .reporter import build_report
    except ImportError:
        from decision_engine import build_assessment_request
        from execution import execute
        from reporter import build_report
    role, domain = permissions["role"], permissions["domain"]
    assessment = build_assessment_request(task, role, domain)
    autonomy_contract = {
        "lifecycle": ["inspect_context", "analyze", "plan", "discover_tools", "execute_via_mcp",
                      "self_test", "recover_and_retest", "report_evidence"],
        "execution_transport": "Connected IDE AI Agent invokes universal MCP Server tools directly",
        "agent_adapter_required": False,
        "tool_ownership": "Shared Intelligent Agent/Tool Manager; install only task-required tools",
        "recovery": "Repair authorized domain failures; report host/cross-domain blockers to Intelligent Engine",
        "completion": "PASS only with executed checks and inspectable MCP operation evidence"
    }
    quality_contract = {
        "stage": assessment["quality_stage"], "qa_kind": assessment["qa_kind"], "required": True,
        "pass_requires": (["final_qa.outcome=PASS", "final_qa.checks", "final_qa.evidence"]
                          if assessment["quality_stage"] == "FINAL_QA"
                          else ["self_test.outcome=PASS", "self_test.checks", "self_test.evidence"]),
        "no_false_pass": True
    }
    payload = {
        "task": task, "engineer": role, "domain": domain, "autonomy": permissions["autonomy"],
        "autonomy_contract": autonomy_contract, "assessment_request": assessment,
        "quality_contract": quality_contract, "capabilities": capabilities,
        "permissions": permissions, "configuration": config, "execution_result": execution_result,
        "tools_directory": str(ROOT.parent.parent / "Tool Manager"),
        "knowledge_directory": str(ROOT / "knowledge"), "logs_directory": str(ROOT / "logs"),
        "instruction": (ROOT / "instruction.md").read_text(encoding="utf-8")
    }
    result = execute(payload, permissions, execution_result, approval_provider)
    return build_report(task, result, permissions)
