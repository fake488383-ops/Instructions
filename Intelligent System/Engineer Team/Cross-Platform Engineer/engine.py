"""Domain Engineer entry point; delegates real workspace actions to the connected IDE AI Agent."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOOL_MANAGER_ROOT = ROOT.parent.parent / "Tool Manager"
if str(TOOL_MANAGER_ROOT) not in sys.path:
    sys.path.insert(0, str(TOOL_MANAGER_ROOT))

try:
    from .decision_engine import build_assessment_request
    from .execution import execute
    from .reporter import build_report
except ImportError:
    from decision_engine import build_assessment_request
    from execution import execute
    from reporter import build_report

from tool_manager import discover_tools


def _load(filename):
    return json.loads((ROOT / filename).read_text(encoding="utf-8"))


def run_task(task, agent_adapter, approval_provider=None):
    permissions, capabilities, config = (
        _load("permissions.json"),
        _load("capabilities.json"),
        _load("configuration.json"),
    )
    if not config.get("enabled", False):
        raise RuntimeError("Engineer is disabled")
    if not isinstance(task, dict) or not task.get("task_id") or not task.get("prompt"):
        raise ValueError("task must include task_id and prompt")
    if agent_adapter is None or not callable(getattr(agent_adapter, "execute", None)):
        raise RuntimeError("Connected IDE AI Agent adapter unavailable; no work executed")

    role = permissions["role"]
    assessment = build_assessment_request(task, role, permissions["domain"])
    available = discover_tools(agent_adapter, task, role, permissions["domain"])
    quality_contract = {
        "stage": assessment["quality_stage"],
        "qa_kind": assessment["qa_kind"],
        "required": True,
        "pass_requires": (
            ["final_qa.outcome=PASS", "final_qa.checks", "final_qa.evidence"]
            if assessment["quality_stage"] == "FINAL_QA"
            else ["self_test.outcome=PASS", "self_test.checks", "self_test.evidence"]
        ),
        "no_false_pass": True,
    }
    payload = {
        "task": task,
        "engineer": role,
        "domain": permissions["domain"],
        "autonomy": permissions["autonomy"],
        "assessment_request": assessment,
        "quality_contract": quality_contract,
        "capabilities": capabilities,
        "permissions": permissions,
        "available_tools": available,
        "tool_manager": "Intelligent System/Tool Manager",
        "instruction": (ROOT / "instruction.md").read_text(encoding="utf-8"),
    }
    result = execute(payload, permissions, agent_adapter, approval_provider)
    return build_report(task, result, permissions)
