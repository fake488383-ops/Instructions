from verification import verify
def report(task,result,policy):
 check=verify(result)
 return {"task_id":task["task_id"],"engineer":policy["role"],"domain":policy["domain"],"status":result["status"],"summary":result["summary"],"changed_files":result.get("changed_files",[]),"tools_used":result.get("tools_used",[]),"checks_executed":result.get("checks_executed",[]),"evidence":result.get("evidence",[]),"unresolved_issues":result.get("unresolved_issues",[]),"limitations":result.get("limitations",[]),"verification":check}
