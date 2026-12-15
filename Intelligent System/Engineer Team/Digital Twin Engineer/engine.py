"""Autonomous domain Engineer runtime entry point."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load(filename):
    return json.loads((ROOT / filename).read_text(encoding="utf-8"))


def _discover_tools(adapter, task, role, domain):
    discover = getattr(adapter, "discover_tools", None)
    if not callable(discover):
        return []
    result = discover({
        "engineer": role, "domain": domain, "task": task,
        "tools_directory": str(ROOT / "Tools"),
        "policy": "Prefer existing tools; install only necessary, compatible, permitted project-local dependencies; record changes."
    })
    if result is None:
        return []
    if not isinstance(result, list):
        raise TypeError("discover_tools must return a list")
    return result


def run_task(task, agent_adapter, approval_provider=None):
    permissions = _load("permissions.json")
    capabilities = _load("capabilities.json")
    config = _load("configuration.json")
    if not config.get("enabled", False):
        raise RuntimeError("Engineer is disabled")
    if not isinstance(task, dict) or not task.get("task_id") or not task.get("prompt"):
        raise ValueError("task must include task_id and prompt")
    if agent_adapter is None or not callable(getattr(agent_adapter, "execute", None)):
        raise RuntimeError("Connected IDE AI Agent adapter unavailable; no work executed")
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
    tools = _discover_tools(agent_adapter, task, role, domain)
    autonomy_contract = {
        "lifecycle": ["inspect_context", "analyze", "plan", "select_tools", "execute",
                      "self_test", "recover_and_retest", "report_evidence"],
        "tool_ownership": "Engineer-local Tools directory; no mandatory central Tool Manager",
        "recovery": "Fix authorized domain failures; escalate blocked or cross-domain work",
        "completion": "PASS only with executed checks and inspectable evidence"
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
        "permissions": permissions, "configuration": config, "available_tools": tools,
        "tools_directory": str(ROOT / "Tools"), "knowledge_directory": str(ROOT / "knowledge"),
        "logs_directory": str(ROOT / "logs"),
        "instruction": (ROOT / "instruction.md").read_text(encoding="utf-8")
    }
    return build_report(task, execute(payload, permissions, agent_adapter, approval_provider), permissions)
