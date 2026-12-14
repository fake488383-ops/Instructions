from .models import *
from .core import GovernancePolicy,normalize_task
from .coordination import collect_assessments,build_plan,execution_waves
from .execution import dispatch
from .verification import validate_execution_result
from .qa import run_final_qa
from .observation import record_event
from .monitoring import update_status


class IntelligentEngine:
 def __init__(self,policy=None):self.policy=policy or GovernancePolicy()
 @classmethod
 def from_config(cls,path=None):return cls(GovernancePolicy.from_file(path))
 def prepare(self,request):
  r=TaskResult(request.task_id,TaskStatus.PREPARED,summary="Task normalized; no agent execution occurred.");record_event(r,"TASK_PREPARED",normalize_task(request));return r
 def run(self,request,gateway):
  r=TaskResult(request.task_id,TaskStatus.ASSESSING)
  if gateway is None:r.status=TaskStatus.BLOCKED;r.blockers.append("No connected AgentGateway.");return r
  try:
   r.assessments=collect_assessments(gateway,request);r.plan=build_plan(r.assessments);waves=execution_waves(r.plan);update_status(r,TaskStatus.PLANNED)
   record_event(r,"PLAN_CREATED",{"items":len(r.plan),"waves":len(waves)});update_status(r,TaskStatus.EXECUTING)
   for wave in waves:
    for item in wave:
     out=dispatch(gateway,item,request);validate_execution_result(out,item.item_id);r.execution.append(out);record_event(r,"WORK_ITEM_COMPLETED",{"item_id":item.item_id,"owner":item.owner})
   update_status(r,TaskStatus.QA);r.qa=run_final_qa(gateway,request,r.execution)
   if len(r.qa)!=2 or any(x.get("status","").upper()!="PASS" for x in r.qa):
    statuses={str(x.get("status","")).upper() for x in r.qa}
    final_status=TaskStatus.FAIL if "FAIL" in statuses else TaskStatus.BLOCKED
    update_status(r,final_status);r.blockers.append("Final QA did not fully pass with required evidence.");return r
   if not r.execution and any(a.outcome.upper() in {"ACTION","IMPLEMENT","CHANGE_REQUIRED"} for a in r.assessments):raise ValueError("Implementation requested without execution evidence.")
   update_status(r,TaskStatus.PASS);r.summary="All 25 assessments, execution evidence, and both evidence-validated QA stages passed."
  except Exception as e:update_status(r,TaskStatus.BLOCKED);r.blockers.append(f"{type(e).__name__}: {e}");record_event(r,"TASK_BLOCKED",{"reason":str(e)})
  return r
