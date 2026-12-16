"""Prepare QA requests for Intelligent Engine's existing Agent Gateway -> Kilo Code route."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
TEAM_ROOT=ROOT.parent
AGENT_ROOT=TEAM_ROOT.parent
PROJECT_ROOT=AGENT_ROOT.parent
TOOLS=AGENT_ROOT/"Tool Manager"/"Tools"
def _load(name): return json.loads((ROOT/name).read_text(encoding="utf-8"))
def _relative(path):
    try: return path.resolve().relative_to(PROJECT_ROOT.resolve()).as_posix()
    except ValueError as exc: raise ValueError(f"Path escapes project root: {path}") from exc
def prepare_task(task):
    if not isinstance(task,dict) or not task.get("task_id") or not str(task.get("prompt",task.get("user_prompt",""))).strip():
        raise ValueError("task must include task_id and prompt/user_prompt")
    permissions,configuration,capabilities=_load("permissions.json"),_load("configuration.json"),_load("capabilities.json")
    if not configuration.get("enabled"): raise RuntimeError("Engineer is disabled")
    try: from .decision_engine import build_assessment_request
    except ImportError: from decision_engine import build_assessment_request
    assessment=build_assessment_request(task,permissions["role"],permissions["domain"])
    return {"task_id":str(task["task_id"]),"engineer":permissions["role"],"domain":permissions["domain"],"task":task,
      "assessment_request":assessment,"engineer_root":_relative(ROOT),"instruction_path":_relative(ROOT/"instruction.md"),
      "permissions_path":_relative(ROOT/"permissions.json"),"configuration_path":_relative(ROOT/"configuration.json"),
      "project_root":".","shared_tool_reference":_relative(TOOLS),
      "gateway_route":"Intelligent Engine -> Agent Gateway -> Kilo Code",
      "execution_owner":"Connected Kilo Code AI Agent using existing MCP tools","orchestration_owner":"Intelligent Engine",
      "permissions":permissions,"configuration":configuration,"capabilities":capabilities,
      "quality_contract":{"stage":"FINAL_QA","qa_kind":assessment["qa_kind"],
      "pass_requires":["checks_executed","evidence","final_qa.outcome=PASS","final_qa.checks","final_qa.evidence"],"no_false_pass":True},
      "report_to":"Intelligent Engine only","evidence_required":True}
def validate_result(result):
    try: from .verification import verify_result
    except ImportError: from verification import verify_result
    return verify_result(result,_load("permissions.json")["role"])
