from ..models import QA_ROLES
def run_final_qa(gateway,task,execution):
 results=[]
 for role in QA_ROLES:
  item=gateway.run_qa(role,task,execution)
  if not isinstance(item,dict):raise TypeError(role+" must return a structured QA result.")
  results.append({"role":role,**item})
  if str(item.get("status","")).upper()!="PASS":break
 return results
