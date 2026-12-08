"""Task/evidence coordination core; project execution belongs to the connected AI Agent."""
from __future__ import annotations
import json, os, re, uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import role_planner

ROOT=Path(__file__).resolve().parent
DATA_DIR=Path(os.environ.get("INTELLIGENT_SYSTEM_DATA",ROOT/"data")).resolve()
TASKS_DIR=DATA_DIR/"tasks"
VALID_STATUSES={"PASS","FAIL","NOT VERIFIED"}
SEVERITIES={"Critical","High","Medium","Low"}
OWNERS={"QA Engineer","QA Automation Engineer","AI Agent"}

def utc_now(): return datetime.now(timezone.utc).isoformat()
def _safe_id(value):
    if not isinstance(value,str) or not re.fullmatch(r"[a-f0-9-]{8,64}",value): raise ValueError("Invalid task ID")
    return value
def _write_json(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix(path.suffix+".tmp")
    temp.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding="utf-8")
    temp.replace(path)
def _read_json(path): return json.loads(path.read_text(encoding="utf-8"))

def health():
    checks={"python":{"status":"PASS","version":os.sys.version.split()[0]},
            "data_directory":{"status":"PASS","path":str(DATA_DIR)},
            "task_store_writable":{"status":"NOT VERIFIED"}}
    try:
        DATA_DIR.mkdir(parents=True,exist_ok=True)
        probe=DATA_DIR/".write_probe"; probe.write_text("ok",encoding="utf-8"); probe.unlink()
        checks["task_store_writable"]={"status":"PASS"}
    except OSError as exc: checks["task_store_writable"]={"status":"FAIL","detail":str(exc)}
    return {"status":"PASS" if all(v["status"]=="PASS" for v in checks.values()) else "FAIL","checked_at":utc_now(),"checks":checks}

def suggest_specialist_roles(request,project_context=""):
    return role_planner.suggest(request,project_context)

def validate_specialist_plan(plan):
    if not isinstance(plan,dict): raise ValueError("plan must be an object")
    roles=plan.get("roles")
    if not isinstance(roles,list) or len(roles)>20: raise ValueError("roles must contain at most 20 entries")
    clean=[]; ids=set()
    for r in roles:
        if not isinstance(r,dict): raise ValueError("each role must be an object")
        rid=str(r.get("role_id","")).strip(); title=str(r.get("title","")).strip(); why=str(r.get("rationale","")).strip()
        resp=r.get("responsibilities",[]); deps=r.get("depends_on",[])
        if not rid or len(rid)>80 or not title or len(title)>100 or not why: raise ValueError("role_id, title and rationale are required")
        if rid in ids: raise ValueError("role_id values must be unique")
        if not isinstance(resp,list) or not resp or not all(isinstance(x,str) and x.strip() for x in resp): raise ValueError("responsibilities must be non-empty strings")
        if not isinstance(deps,list) or not all(isinstance(x,str) for x in deps): raise ValueError("depends_on must be a list")
        ids.add(rid); clean.append({"role_id":rid,"title":title,"rationale":why,"responsibilities":[x.strip() for x in resp],"depends_on":deps})
    for r in clean:
        if r["role_id"] in r["depends_on"] or len(set(r["depends_on"])) != len(r["depends_on"]) or any(x not in ids for x in r["depends_on"]):
            raise ValueError("invalid role dependency")
    order=plan.get("execution_order",[r["role_id"] for r in clean])
    if not isinstance(order,list) or not all(isinstance(item,str) for item in order) or len(order)!=len(ids) or set(order)!=ids: raise ValueError("execution_order must contain each role_id exactly once")
    # Require a topological order and reject dependency cycles before execution.
    positions={role_id:index for index,role_id in enumerate(order)}
    for role in clean:
        if any(positions[dependency] >= positions[role["role_id"]] for dependency in role["depends_on"]):
            raise ValueError("execution_order must place every dependency before its dependent role")
    qa_roles=plan.get("qa_roles",[])
    if not isinstance(qa_roles,list) or not all(isinstance(item,dict) and
        isinstance(item.get("owner"),str) and item.get("owner","").strip() and
        isinstance(item.get("purpose"),str) and item.get("purpose","").strip() for item in qa_roles):
        raise ValueError("qa_roles must contain owner and purpose strings")
    lead=plan.get("lead_role")
    if lead is not None and lead not in ids: raise ValueError("lead_role must belong to this task")
    return {"analysis_method":"host_ai_agent","status":"HOST_PLAN_SUBMITTED" if clean else "NEEDS_HOST_ANALYSIS",
            "confidence":str(plan.get("confidence","HOST_DECLARED")).upper(),"roles":clean,
            "qa_roles":qa_roles,"execution_order":order,"lead_role":lead,
            "lead_scope":"This task only" if lead else None,"parallel_execution":"NOT_ASSUMED","limitations":[]}

def create_task(title,request,acceptance_criteria=None,project_path=None,project_context=""):
    if not isinstance(title,str) or not isinstance(request,str) or not title.strip() or not request.strip(): raise ValueError("title and request are required")
    criteria=[str(x).strip() for x in (acceptance_criteria or []) if str(x).strip()]
    if not criteria: criteria=["AI Agent confirms the requested change is implemented","Applicable automated checks have evidence-backed results","Manual UI verification is completed when user-visible behavior changes"]
    tid=str(uuid.uuid4())
    task={"task_id":tid,"title":title.strip(),"request":request.strip(),"project_path":project_path,
          "created_at":utc_now(),"updated_at":utc_now(),"state":"PLANNED","acceptance_criteria":criteria,"acceptance_results":{x:{"status":"NOT VERIFIED","evidence":[],"summary":""} for x in criteria},
          "specialist_plan":suggest_specialist_roles(request,project_context),
          "plan":[{"owner":"AI Agent","action":"Inspect project and refine/submit task-scoped specialist plan"},
                  {"owner":"AI Agent","action":"Implement using only relevant specialist responsibilities"},
                  {"owner":"QA Automation Engineer","action":"Run relevant automated and regression checks"},
                  {"owner":"QA Engineer","action":"Manually verify real UI when applicable"},
                  {"owner":"Intelligent System","action":"Evaluate evidence and return actionable failures"},
                  {"owner":"AI Agent","action":"Fix defects and request retesting"}],
          "checks":[],"findings":[],"feedback":[],"completion":"NOT VERIFIED"}
    _write_json(TASKS_DIR/f"{tid}.json",task); return task

def record_acceptance_criterion(task_id,criterion,status,summary,evidence=None):
    if status not in VALID_STATUSES: raise ValueError("status must be PASS, FAIL or NOT VERIFIED")
    if not isinstance(criterion,str) or not criterion.strip(): raise ValueError("criterion is required")
    if not isinstance(summary,str) or not summary.strip(): raise ValueError("summary is required")
    if evidence is not None and (not isinstance(evidence,list) or not all(isinstance(x,str) and x.strip() for x in evidence)):
        raise ValueError("evidence must be a list of non-empty strings")
    task=get_task(task_id); key=criterion.strip()
    if key not in task["acceptance_criteria"]: raise ValueError("criterion is not part of this task")
    task.setdefault("acceptance_results",{})[key]={"status":status,"summary":summary.strip(),
        "evidence":[str(x) for x in (evidence or [])],"recorded_at":utc_now()}
    if status=="FAIL":
        task["state"]="NEEDS_FIX"
        task["feedback"].append({"created_at":utc_now(),"to":"AI Agent","test_name":"Acceptance: "+key,
            "resolved_at":None,"message":"Acceptance criterion failed: "+summary.strip(),
            "evidence":[str(x) for x in (evidence or [])],"severity":"High",
            "action":"Fix the criterion and submit a new evidence-backed assessment."})
    elif status=="PASS":
        for item in task["feedback"]:
            if item.get("test_name")=="Acceptance: "+key and item.get("resolved_at") is None:
                item["resolved_at"]=utc_now()
    task["updated_at"]=utc_now(); _refresh_completion(task)
    _write_json(TASKS_DIR/f"{task_id}.json",task)
    return task["acceptance_results"][key]

def get_task(task_id):
    p=TASKS_DIR/f"{_safe_id(task_id)}.json"
    if not p.is_file(): raise FileNotFoundError("Task not found")
    return _read_json(p)
def submit_specialist_plan(task_id,plan):
    task=get_task(task_id); task["specialist_plan"]=validate_specialist_plan(plan); task["updated_at"]=utc_now()
    _write_json(TASKS_DIR/f"{task_id}.json",task); return task["specialist_plan"]
def list_tasks(limit=20):
    if not isinstance(limit,int) or not 1<=limit<=100: raise ValueError("limit must be between 1 and 100")
    if not TASKS_DIR.exists(): return []
    paths=sorted(TASKS_DIR.glob("*.json"),key=lambda p:p.stat().st_mtime,reverse=True)
    return [{"task_id":x["task_id"],"title":x["title"],"state":x["state"],"completion":x["completion"],"updated_at":x["updated_at"]} for x in (_read_json(p) for p in paths[:limit])]
def record_result(task_id,engineer,test_name,status,summary,evidence=None,severity="Medium",expected="",actual="",command="",metrics=None):
    if status not in VALID_STATUSES: raise ValueError("status must be PASS, FAIL or NOT VERIFIED")
    if engineer not in OWNERS: raise ValueError("Unknown result owner")
    if severity not in SEVERITIES: raise ValueError("Invalid severity")
    if not isinstance(test_name,str) or not test_name.strip() or not isinstance(summary,str) or not summary.strip(): raise ValueError("test_name and summary are required")
    if evidence is not None and (not isinstance(evidence,list) or not all(isinstance(x,str) and x.strip() for x in evidence)):
        raise ValueError("evidence must be a list of non-empty strings")
    if not isinstance(metrics, (dict, type(None))): raise ValueError("metrics must be an object")
    task=get_task(task_id); result={"result_id":str(uuid.uuid4()),"engineer":engineer,"test_name":test_name.strip(),"status":status,
      "summary":summary.strip(),"severity":severity,"expected":expected,"actual":actual,"command":command,
      "evidence":[str(x) for x in (evidence or [])],"metrics":metrics or {},"recorded_at":utc_now()}
    task["checks"].append(result)
    if status=="FAIL":
        task["findings"].append(result); task["state"]="NEEDS_FIX"
        task["feedback"].append({"created_at":utc_now(),"to":"AI Agent","test_name":test_name.strip(),"resolved_at":None,
          "message":f"{engineer}: {test_name} failed. {summary}","expected":expected,"actual":actual,
          "evidence":result["evidence"],"severity":severity,"action":"Investigate, fix, then rerun affected checks."})
    elif status=="PASS":
        for item in task["feedback"]:
            if item.get("test_name")==test_name.strip() and item.get("resolved_at") is None: item["resolved_at"]=utc_now()
        if task["state"]=="PLANNED": task["state"]="TESTING"
    task["updated_at"]=utc_now(); _refresh_completion(task); _write_json(TASKS_DIR/f"{task_id}.json",task); return result

def _refresh_completion(task):
    latest={}
    for item in task["checks"]: latest[item["test_name"]]=item
    check_statuses=[x["status"] for x in latest.values()]
    criteria=task.get("acceptance_results",{})
    criterion_statuses=[criteria.get(x,{}).get("status","NOT VERIFIED") for x in task["acceptance_criteria"]]
    if "FAIL" in check_statuses or "FAIL" in criterion_statuses:
        task["completion"],task["state"]="FAIL","NEEDS_FIX"
    elif (latest and all(x.get("status")=="PASS" and bool(x.get("evidence")) for x in latest.values())
          and criterion_statuses and all(x=="PASS" for x in criterion_statuses)
          and all(bool(criteria.get(name,{}).get("evidence")) for name in task["acceptance_criteria"])
          and not any(item.get("resolved_at") is None for item in task.get("feedback",[]))):
        task["completion"],task["state"]="PASS","VERIFIED"
    else:
        task["completion"]="NOT VERIFIED"
        if task["state"]=="VERIFIED": task["state"]="TESTING"
def get_feedback(task_id): return [x for x in get_task(task_id)["feedback"] if x.get("resolved_at") is None]
def evaluate_task(task_id):
    task=get_task(task_id); latest={}
    for item in task["checks"]: latest[item["test_name"]]=item
    _refresh_completion(task)
    _write_json(TASKS_DIR/f"{task_id}.json",task)
    return {"task_id":task_id,"state":task["state"],"completion":task["completion"],
      "acceptance_criteria":task["acceptance_criteria"],"acceptance_results":task.get("acceptance_results",{}),
      "criteria_passed":sum(task.get("acceptance_results",{}).get(x,{}).get("status")=="PASS" for x in task["acceptance_criteria"]),
      "criteria_total":len(task["acceptance_criteria"]),"recorded_checks":len(task["checks"]),
      "latest_check_count":len(latest),"passed_checks":sum(x["status"]=="PASS" for x in latest.values()),
      "failed_checks":sum(x["status"]=="FAIL" for x in latest.values()),
      "not_verified_checks":sum(x["status"]=="NOT VERIFIED" for x in latest.values()),
      "open_feedback":len(get_feedback(task_id)),"specialist_plan_status":task["specialist_plan"]["status"],
      "warning":"PASS requires every acceptance criterion and every latest recorded check to have evidence-backed PASS status."}
