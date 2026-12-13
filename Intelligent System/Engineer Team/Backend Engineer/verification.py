"""Validate execution evidence; this does not replace role-specific tests or independent QA."""
def verify(result):
 if not isinstance(result,dict): raise TypeError("result must be a dictionary")
 if result.get("status") not in {"PASS","FAIL","BLOCKED","NO_CHANGE","PARTIAL"}: raise ValueError("invalid status")
 if not result.get("summary"): raise ValueError("summary required")
 if result["status"]=="PASS" and not result.get("evidence"): raise ValueError("PASS requires evidence")
 return {"valid":True,"status":result["status"],"evidence_count":len(result.get("evidence",[]))}
