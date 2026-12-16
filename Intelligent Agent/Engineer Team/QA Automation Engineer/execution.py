"""Validate QA task data and evidence; host operations run via the existing Agent Gateway."""
def validate_task(task):
    if not isinstance(task,dict) or not task.get("task_id") or not str(task.get("prompt",task.get("user_prompt",""))).strip():
        raise ValueError("task_id and prompt/user_prompt are required")
    return True

def validate_gateway_result(result,qa_kind):
    if not isinstance(result,dict): raise TypeError("Gateway result must be a dictionary")
    if result.get("status") not in {"PASS","FAIL","BLOCKED","PARTIAL","NO_CHANGE"}: raise ValueError("Invalid result status")
    if not str(result.get("summary","")).strip(): raise ValueError("Result summary is required")
    if result["status"]=="PASS":
        qa=result.get("final_qa")
        if not isinstance(qa,dict) or qa.get("kind")!=qa_kind or qa.get("outcome")!="PASS":
            raise ValueError(f"PASS requires final_qa kind={qa_kind} and outcome=PASS")
        if not qa.get("checks") or not qa.get("evidence"): raise ValueError("PASS requires checks and evidence")
    return result
