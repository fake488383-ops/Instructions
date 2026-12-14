from .models import ENGINEER_ROLES,WorkItem

def validate_assessments(items):
 if [x.role for x in items]!=list(ENGINEER_ROLES):raise ValueError("All 25 assessments must be returned in canonical order.")
 for x in items:
  if x.outcome.upper() not in {"ACTION","IMPLEMENT","CHANGE_REQUIRED","NO_CHANGE","BLOCKED"} or not x.summary.strip():raise ValueError("Invalid or unjustified assessment: "+x.role)
def build_plan(assessments):
 out=[]
 for a in assessments:
  if a.outcome.upper() not in {"ACTION","IMPLEMENT","CHANGE_REQUIRED"}:continue
  for i,action in enumerate(a.actions,1):
   d=str(action.get("description","")).strip()
   if d:out.append(WorkItem(f"{a.role}:{i}",a.role,d,list(action.get("depends_on",a.dependencies)),list(action.get("acceptance_criteria",[]))))
 return out
def execution_waves(items):
 graph={x.item_id:set(x.depends_on) for x in items};known=set(graph)
 if any(v-known for v in graph.values()):raise ValueError("Unknown dependency in execution plan.")
 done=set();pending={x.item_id:x for x in items};waves=[]
 while pending:
  ready=[x for x in pending.values() if set(x.depends_on)<=done]
  if not ready:raise ValueError("Dependency cycle detected.")
  waves.append(ready)
  for x in ready:done.add(x.item_id);pending.pop(x.item_id)
 return waves
