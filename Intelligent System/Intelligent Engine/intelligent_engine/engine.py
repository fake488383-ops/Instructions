from pathlib import Path
import json
from .models import *
from .orchestration import validate_assessments,build_plan,execution_waves
from .verification import validate_execution_result
from .monitoring import record_event
class IntelligentEngine:
 def __init__(self,config=None):
  self.config=config or {}
 @classmethod
 def from_config(cls,path=None):
  p=Path(path) if path else Path(__file__).resolve().parents[1]/"config"/"engine.json"
  return cls(json.loads(p.read_text(encoding="utf-8")) if p.exists() else {})
 def prepare(self,request):
  r=TaskResult(request.task_id,TaskStatus.PREPARED,summary="Task normalized; no agent execution occurred.");record_event(r,"TASK_PREPARED",{"prompt":request.prompt,"workspace":request.workspace});return r
 def run(self,request,gateway):
  r=TaskResult(request.task_id,TaskStatus.ASSESSING)
  if gateway is None:r.status=TaskStatus.BLOCKED;r.blockers.append("No connected AgentGateway.");return r
  try:
   for role in ENGINEER_ROLES:
    a=gateway.assess(role,request)
    if a.role!=role:raise ValueError("Gateway returned an out-of-order Engineer assessment.")
    r.assessments.append(a)
   validate_assessments(r.assessments);r.plan=build_plan(r.assessments);waves=execution_waves(r.plan);r.status=TaskStatus.PLANNED
   r.status=TaskStatus.EXECUTING
   for wave in waves:
    for item in wave:
     output=gateway.execute(item,request);validate_execution_result(output,item.item_id);r.execution.append(output)
   r.status=TaskStatus.QA
   for role in QA_ROLES:
    q=gateway.run_qa(role,request,r.execution);r.qa.append({"role":role,**q})
    if str(q.get("status","")).upper()!="PASS":r.status=TaskStatus.FAIL;r.blockers.append(role+" failed.");return r
   if not r.execution and any(a.outcome.upper() in {"ACTION","IMPLEMENT","CHANGE_REQUIRED"} for a in r.assessments):raise ValueError("Implementation requested but no execution evidence returned.")
   r.status=TaskStatus.PASS;r.summary="All assessments, execution evidence, and both QA stages passed."
  except Exception as e:r.status=TaskStatus.BLOCKED;r.blockers.append(f"{type(e).__name__}: {e}")
  record_event(r,"TASK_"+r.status.value,{"execution_items":len(r.execution)});return r
