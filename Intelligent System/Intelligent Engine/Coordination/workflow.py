from ..models import ENGINEER_ROLES,WorkItem
def collect_assessments(gateway,task):
 out=[]
 for role in ENGINEER_ROLES:
  a=gateway.assess(role,task)
  if a.role!=role or a.outcome.upper() not in {"ACTION","IMPLEMENT","CHANGE_REQUIRED","NO_CHANGE","BLOCKED"} or not a.summary.strip():raise ValueError("Missing, invalid, or out-of-order assessment: "+role)
  out.append(a)
 return out
def build_plan(assessments):
 return [WorkItem(f"{a.role}:{i}",a.role,str(x["description"]),list(x.get("depends_on",a.dependencies)),list(x.get("acceptance_criteria",[]))) for a in assessments if a.outcome.upper() in {"ACTION","IMPLEMENT","CHANGE_REQUIRED"} for i,x in enumerate(a.actions,1) if str(x.get("description","")).strip()]
def execution_waves(items):
 pending={x.item_id:x for x in items};known=set(pending);done=set();waves=[]
 if any(set(x.depends_on)-known for x in items):raise ValueError("Unknown dependency.")
 while pending:
  ready=[x for x in pending.values() if set(x.depends_on)<=done]
  if not ready:raise ValueError("Dependency cycle.")
  waves.append(ready)
  for x in ready:done.add(x.item_id);pending.pop(x.item_id)
 return waves
