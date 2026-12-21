"""Evidence-gated workflow controller for Intelligent Brain.

The connected IDE AI Agent performs host-side dispatch and execution.
This module records decisions and enforces workflow gates; it does not
impersonate Engineers or execute project code itself.
"""
from __future__ import annotations
import argparse, json, sqlite3, uuid
from datetime import datetime, timezone
from pathlib import Path

BRAIN_DIR = Path(__file__).resolve().parents[1]
AGENT_DIR = BRAIN_DIR.parent
TEAM_DIR = AGENT_DIR / "Engineer Team"
RUNTIME_DIR = Path(__file__).resolve().parent
DB_PATH = RUNTIME_DIR / "brain_tasks.sqlite3"
ENGINEERS = [
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer",
    "Backend Engineer", "Blockchain Engineer", "Cross-Platform Engineer",
    "Database Engineer", "DevOps Engineer", "Digital Twin Engineer",
    "Frontend Engineer", "Geospatial Engineer", "Governance Engineer",
    "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer",
    "Release Engineer", "Reliability Engineer", "Robotics Engineer",
    "Security Engineer", "Sustaining Engineer", "QA Automation Engineer",
    "QA Testing Engineer",
]
DOMAIN_ENGINEERS = ENGINEERS[:23]
QA_AUTO, QA_TEST = ENGINEERS[23], ENGINEERS[24]
# Preserve the canonical role name while matching the existing repository folder.
ENGINEER_FOLDER_MAP = {"Geospatial Engineer": "Geospatial Systems Engineer"}

def timestamp():
    return datetime.now(timezone.utc).isoformat()

def connect():
    RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS tasks (
        task_id TEXT PRIMARY KEY, status TEXT NOT NULL, state_json TEXT NOT NULL)""")
    return db

def emit(data):
    print(json.dumps(data, ensure_ascii=False, indent=2))

def load(db, task_id):
    row = db.execute("SELECT state_json FROM tasks WHERE task_id=?", (task_id,)).fetchone()
    if row is None:
        raise ValueError("Unknown task ID.")
    return json.loads(row["state_json"])

def save(db, state):
    state["updated_at"] = timestamp()
    db.execute("UPDATE tasks SET status=?, state_json=? WHERE task_id=?",
               (state["status"], json.dumps(state, ensure_ascii=False), state["task_id"]))
    db.commit()

def start(task, project_root):
    if not task.strip():
        raise ValueError("Task cannot be empty.")
    missing = [n for n in ENGINEERS
               if not (TEAM_DIR / ENGINEER_FOLDER_MAP.get(n, n)).is_dir()]
    if missing:
        raise ValueError("25-Engineer inventory mismatch: " + ", ".join(missing))
    tid, now = uuid.uuid4().hex, timestamp()
    state = {"task_id": tid, "task": task.strip(), "project_root": project_root,
        "status": "ASSESSMENT_PENDING", "created_at": now, "updated_at": now,
        "assessments": {n: {"decision": "PENDING"} for n in ENGINEERS},
        "engineer_results": {}, "qa": {QA_AUTO: {"status": "PENDING"},
        QA_TEST: {"status": "PENDING"}}, "repair_owner": None, "history": []}
    with connect() as db:
        db.execute("INSERT INTO tasks VALUES (?, ?, ?)",
                   (tid, state["status"], json.dumps(state, ensure_ascii=False)))
    return {"task_id": tid, "status": state["status"],
        "dispatch": [{"engineer": n, "instruction":
        "Independently assess this task. ACCEPT only your own domain work; otherwise REJECT with reason. No implementation during assessment. ACCEPT must state in-domain scope, risks and dependencies."}
        for n in ENGINEERS]}

def assessment(tid, engineer, decision, reason, scope):
    if engineer not in ENGINEERS or decision.upper() not in ("ACCEPT", "REJECT"):
        raise ValueError("Invalid Engineer or decision.")
    if not reason.strip() or (decision.upper() == "ACCEPT" and not scope.strip()):
        raise ValueError("Reason required; ACCEPT also requires an in-domain scope.")
    with connect() as db:
        s = load(db, tid)
        if s["status"] != "ASSESSMENT_PENDING":
            raise ValueError("Assessment gate is closed.")
        s["assessments"][engineer] = {"decision": decision.upper(),
            "reason": reason.strip(), "scope": scope.strip(), "at": timestamp()}
        count = sum(x["decision"] != "PENDING" for x in s["assessments"].values())
        accepted = [n for n,x in s["assessments"].items() if x["decision"] == "ACCEPT"]
        if count == 25:
            s["status"] = "IMPLEMENTATION_READY" if accepted else "BLOCKED_NO_APPLICABLE_ENGINEER"
        save(db, s)
        return {"assessment_count": count, "required": 25, "status": s["status"],
            "implementation_dispatch": accepted if count == 25 else []}

def engineer_result(tid, engineer, result, evidence):
    if engineer not in DOMAIN_ENGINEERS or result.upper() not in ("IN_PROGRESS","PASS","FAIL"):
        raise ValueError("Only the 23 domain Engineers can submit IN_PROGRESS/PASS/FAIL.")
    if not evidence.strip():
        raise ValueError("Execution and test evidence is required.")
    with connect() as db:
        s = load(db, tid)
        if s["status"] not in ("IMPLEMENTATION_READY","IMPLEMENTATION_IN_PROGRESS",
                               "REPAIR_REQUIRED"):
            raise ValueError("Implementation gate is not open.")
        if s["assessments"][engineer]["decision"] != "ACCEPT":
            raise ValueError("Engineer did not accept this domain assignment.")
        result = result.upper()
        s["engineer_results"][engineer] = {"status":result,"evidence":evidence.strip(),"at":timestamp()}
        s["repair_owner"] = engineer if result == "FAIL" else None
        accepted = [n for n in DOMAIN_ENGINEERS if s["assessments"][n]["decision"] == "ACCEPT"]
        if result == "FAIL":
            s["status"] = "REPAIR_REQUIRED"
        elif result == "IN_PROGRESS":
            s["status"] = "IMPLEMENTATION_IN_PROGRESS"
        elif all(s["engineer_results"].get(n,{}).get("status") == "PASS" for n in accepted):
            s["status"] = "QA_AUTOMATION_PENDING"
        else:
            s["status"] = "IMPLEMENTATION_IN_PROGRESS"
        save(db,s)
        return {"status":s["status"],"repair_owner":s["repair_owner"]}

def qa_result(tid, engineer, result, evidence, defect_owner=""):
    if engineer not in (QA_AUTO, QA_TEST) or result.upper() not in ("PASS","FAIL") or not evidence.strip():
        raise ValueError("Invalid QA submission; evidence is mandatory.")
    with connect() as db:
        s=load(db,tid)
        expected = QA_AUTO if s["status"] == "QA_AUTOMATION_PENDING" else (
            QA_TEST if s["status"] == "QA_TESTING_PENDING" else None)
        if engineer != expected:
            raise ValueError("QA order/state violation; expected " + str(expected))
        result=result.upper()
        if result == "FAIL":
            if defect_owner not in DOMAIN_ENGINEERS or s["assessments"][defect_owner]["decision"] != "ACCEPT":
                raise ValueError("QA FAIL requires an accepted, responsible domain Engineer.")
            s["status"], s["repair_owner"] = "REPAIR_REQUIRED", defect_owner
            s["qa"][engineer]={"status":"FAIL","evidence":evidence,"defect_owner":defect_owner}
        else:
            s["qa"][engineer]={"status":"PASS","evidence":evidence,"at":timestamp()}
            s["status"] = "QA_TESTING_PENDING" if engineer == QA_AUTO else "TASK_PASS"
        save(db,s)
        return {"status":s["status"],"repair_owner":s["repair_owner"]}

def status(tid):
    with connect() as db:
        return load(db,tid)

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="cmd",required=True)
    x=sub.add_parser("start"); x.add_argument("--task",required=True); x.add_argument("--project-root",default="")
    x=sub.add_parser("assessment")
    for key in ("task-id","engineer","decision","reason"): x.add_argument("--"+key,required=True)
    x.add_argument("--scope",default="")
    x=sub.add_parser("engineer-result")
    for key in ("task-id","engineer","result","evidence"): x.add_argument("--"+key,required=True)
    x=sub.add_parser("qa-result")
    for key in ("task-id","engineer","result","evidence"): x.add_argument("--"+key,required=True)
    x.add_argument("--defect-owner",default="")
    x=sub.add_parser("status"); x.add_argument("--task-id",required=True)
    a=p.parse_args()
    try:
        if a.cmd=="start": out=start(a.task,a.project_root)
        elif a.cmd=="assessment": out=assessment(a.task_id,a.engineer,a.decision,a.reason,a.scope)
        elif a.cmd=="engineer-result": out=engineer_result(a.task_id,a.engineer,a.result,a.evidence)
        elif a.cmd=="qa-result": out=qa_result(a.task_id,a.engineer,a.result,a.evidence,a.defect_owner)
        else: out=status(a.task_id)
        emit(out)
    except (ValueError,sqlite3.Error) as e:
        emit({"status":"error","message":str(e)}); raise SystemExit(1)

if __name__ == "__main__":
    main()
