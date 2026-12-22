"""Intelligent Brain: persistent, evidence-gated workflow controller.
The connected IDE AI Agent performs host-side dispatch and execution.
Brain records decisions and enforces gates; it does not execute project code.
"""
import argparse
import json
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BRAIN_DIR = Path(__file__).resolve().parents[1]
TEAM_DIR = BRAIN_DIR.parent / "Engineer Team"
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
QA_AUTO, QA_TEST = ENGINEERS[23:]
FOLDER_MAP = {"Geospatial Engineer": "Geospatial Systems Engineer"}


def now():
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def connect():
    RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH, timeout=20)
    db.row_factory = sqlite3.Row
    try:
        db.execute("PRAGMA busy_timeout=20000")
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("""CREATE TABLE IF NOT EXISTS tasks (
            task_id TEXT PRIMARY KEY, status TEXT NOT NULL, state_json TEXT NOT NULL
        )""")
        db.execute("BEGIN IMMEDIATE")
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def load(db, task_id):
    row = db.execute("SELECT state_json FROM tasks WHERE task_id=?", (task_id,)).fetchone()
    if row is None:
        raise ValueError("Unknown task ID.")
    return json.loads(row["state_json"])


def save(db, state):
    state["updated_at"] = now()
    changed = db.execute(
        "UPDATE tasks SET status=?, state_json=? WHERE task_id=?",
        (state["status"], json.dumps(state, ensure_ascii=False), state["task_id"]),
    ).rowcount
    if changed != 1:
        raise ValueError("Task state persistence failed.")


def validate_evidence(value: Any, label: str):
    if not isinstance(value, dict):
        raise ValueError(label + " evidence must be a structured JSON object.")
    if not isinstance(value.get("summary"), str) or not value["summary"].strip():
        raise ValueError(label + " evidence requires summary.")
    commands = value.get("commands")
    if not isinstance(commands, list) or not commands or not all(
        isinstance(x, str) and x.strip() for x in commands
    ):
        raise ValueError(label + " evidence requires actual executed commands.")
    if type(value.get("exit_code")) is not int or value.get("exit_code") != 0:
        raise ValueError(label + " evidence requires exit_code=0.")
    checks = value.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError(label + " evidence requires checks.")
    if any(not isinstance(x, dict) or x.get("status") != "PASS"
           or not isinstance(x.get("name"), str) or not x["name"].strip()
           for x in checks):
        raise ValueError(label + " evidence contains a missing/non-PASS check.")
    artifacts = value.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts or not all(
        isinstance(x, str) and x.strip() for x in artifacts
    ):
        raise ValueError(label + " evidence requires real artifact/log paths or URLs.")
    return value


def start(task, project_root=""):
    if not isinstance(task, str) or not task.strip():
        raise ValueError("Task cannot be empty.")
    missing = [n for n in ENGINEERS if not (
        TEAM_DIR / FOLDER_MAP.get(n, n)
    ).is_dir()]
    if missing:
        raise ValueError("25-Engineer inventory mismatch: " + ", ".join(missing))
    tid, stamp = uuid.uuid4().hex, now()
    state = {
        "schema_version": 3, "task_id": tid, "task": task.strip(),
        "project_root": project_root if isinstance(project_root, str) else "",
        "status": "ASSESSMENT_PENDING", "created_at": stamp, "updated_at": stamp,
        "assessments": {n: {"decision": "PENDING"} for n in ENGINEERS},
        "clearances": {n: {"status": "NOT_READY"} for n in DOMAIN_ENGINEERS},
        "engineer_results": {},
        "qa": {n: {"status": "PENDING", "runs": []} for n in (QA_AUTO, QA_TEST)},
        "repair_owner": None, "history": [{"event": "TASK_CREATED", "at": stamp}],
    }
    with connect() as db:
        db.execute("INSERT INTO tasks VALUES (?,?,?)",
                   (tid, state["status"], json.dumps(state, ensure_ascii=False)))
    return {
        "task_id": tid, "status": state["status"], "assessment_required": 25,
        "implementation_dispatch": [],
        "dispatch": [{
            "engineer": n, "phase": "INDEPENDENT_ASSESSMENT",
            "instruction": (
                "Assess independently. Submit exactly one decision: APPLICABLE, REVIEW_ONLY, "
                "or NOT_APPLICABLE, with a clear reason. Every APPLICABLE Domain Engineer "
                "must submit its own technical_plan containing non-empty planned_files and "
                "execution_dependencies. Performance Engineer must assess performance on "
                "every development task. QA Engineers assess QA scope but never implement "
                "product code. Do not implement during assessment."
            )
        } for n in ENGINEERS],
    }


def assessment(task_id, engineer, decision, reason, scope="", findings=None, risks=None, dependencies=None, recommendations=None, technical_plan=None):
    decision = decision.upper() if isinstance(decision, str) else ""
    if engineer not in ENGINEERS or decision not in ("APPLICABLE", "REVIEW_ONLY", "NOT_APPLICABLE"):
        raise ValueError("Decision must be APPLICABLE, REVIEW_ONLY or NOT_APPLICABLE.")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("Assessment reason is required.")
    if decision in ("APPLICABLE", "REVIEW_ONLY") and (not isinstance(scope, str) or not scope.strip()):
        raise ValueError(decision + " requires explicit in-domain scope.")
    plan = None
    if decision == "APPLICABLE" and engineer in DOMAIN_ENGINEERS:
        if not isinstance(technical_plan, dict):
            raise ValueError("APPLICABLE Domain Engineer requires its own technical_plan.")
        files = technical_plan.get("planned_files")
        deps = technical_plan.get("execution_dependencies")
        if not isinstance(files, list) or not files or not all(isinstance(x, str) and x.strip() for x in files):
            raise ValueError("technical_plan.planned_files must be a non-empty list.")
        if not isinstance(deps, list) or any(not isinstance(x, str) or x not in DOMAIN_ENGINEERS for x in deps):
            raise ValueError("technical_plan.execution_dependencies must list valid Domain Engineer names.")
        if engineer in deps or len(set(deps)) != len(deps):
            raise ValueError("Dependencies cannot include self or duplicates.")
        plan = {"planned_files": list(dict.fromkeys(files)), "execution_dependencies": deps}
    details = {"findings": findings or [], "risks": risks or [], "dependencies": dependencies or [], "recommendations": recommendations or []}
    if any(not isinstance(v, list) or any(not isinstance(x, str) or not x.strip() for x in v) for v in details.values()):
        raise ValueError("Findings, risks, dependencies and recommendations must be lists of non-empty strings.")
    with connect() as db:
        s = load(db, task_id)
        if s["status"] != "ASSESSMENT_PENDING":
            raise ValueError("Assessment gate is closed.")
        if s["assessments"][engineer]["decision"] != "PENDING":
            raise ValueError("Duplicate assessment rejected.")
        s["assessments"][engineer] = {
            "decision": decision, "reason": reason.strip(),
            "scope": scope.strip() if isinstance(scope, str) else "", **details, "at": now()
        }
        count = sum(x["decision"] != "PENDING" for x in s["assessments"].values())
        applicable = [n for n in DOMAIN_ENGINEERS if s["assessments"][n]["decision"] == "APPLICABLE"]
        if plan is not None:
            s["assessments"][engineer]["technical_plan"] = plan
        if count == 25:
            s["status"] = "IMPLEMENTATION_READY" if applicable else "BLOCKED_NO_APPLICABLE_ENGINEER"
            s["history"].append({"event": "ASSESSMENT_GATE_CLOSED",
                                 "applicable": applicable, "at": now()})
        save(db, s)
        return {
            "assessment_count": count, "required": 25, "remaining": 25-count,
            "status": s["status"],
            "implementation_dispatch": applicable if count == 25 else [],
            "decision_colors": {"APPLICABLE": "green", "REVIEW_ONLY": "blue", "NOT_APPLICABLE": "grey"},
            "decision_badges": {"APPLICABLE": "🟢 APPLICABLE", "REVIEW_ONLY": "🔵 REVIEW_ONLY", "NOT_APPLICABLE": "⚪ NOT_APPLICABLE"},
        }


def authorize_deliverable(task_id, engineer):
    """Record per-domain READY_TO_START only after all 25 assessments and dependency checks."""
    if engineer not in DOMAIN_ENGINEERS:
        raise ValueError("Only Domain Engineers can receive implementation clearance.")
    with connect() as db:
        s = load(db, task_id)
        if sum(x["decision"] != "PENDING" for x in s["assessments"].values()) != 25:
            raise ValueError("25/25 assessment gate is not complete.")
        assessment_record = s["assessments"][engineer]
        if assessment_record["decision"] != "APPLICABLE":
            raise ValueError("Only APPLICABLE Domain Engineers can receive clearance.")
        plan = assessment_record.get("technical_plan") or {}
        dependencies = plan.get("execution_dependencies", [])
        applicable_names = [name for name in DOMAIN_ENGINEERS
                             if s["assessments"][name]["decision"] == "APPLICABLE"]
        invalid_dependencies = [name for name in dependencies
                               if s["assessments"][name]["decision"] != "APPLICABLE"]
        if invalid_dependencies:
            raise ValueError("Dependencies must target APPLICABLE Engineers: " + ", ".join(invalid_dependencies))
        graph = {name: (s["assessments"][name].get("technical_plan") or {}).get("execution_dependencies", [])
                 for name in applicable_names}
        visiting, visited = set(), set()
        def visit(node):
            if node in visiting:
                raise ValueError("Execution dependency cycle detected at " + node)
            if node in visited:
                return
            visiting.add(node)
            for dependency in graph.get(node, []):
                if dependency not in graph:
                    raise ValueError("Dependency is not APPLICABLE: " + dependency)
                visit(dependency)
            visiting.remove(node)
            visited.add(node)
        for node in graph:
            visit(node)
        waiting = [name for name in dependencies
                   if s["engineer_results"].get(name, {}).get("status") != "PASS"]
        if waiting:
            s["clearances"][engineer] = {"status": "WAITING_DEPENDENCY", "waiting_for": waiting, "at": now()}
            save(db, s)
            return {"status": "WAITING_DEPENDENCY", "waiting_for": waiting, "color": "yellow", "badge": "🟡 WAITING_DEPENDENCY"}
        files = set(plan.get("planned_files", []))
        for other in DOMAIN_ENGINEERS:
            if other == engineer or s["assessments"][other]["decision"] != "APPLICABLE":
                continue
            other_plan = s["assessments"][other].get("technical_plan") or {}
            overlap = files.intersection(other_plan.get("planned_files", []))
            if overlap:
                raise ValueError("Planned file ownership conflict with " + other + ": " + ", ".join(sorted(overlap)))
        s["clearances"][engineer] = {"status": "READY_TO_START", "at": now()}
        s["status"] = "IMPLEMENTATION_IN_PROGRESS"
        s["history"].append({"event": "READY_TO_START", "engineer": engineer, "at": now()})
        save(db, s)
        return {"status": "READY_TO_START", "engineer": engineer, "color": "green", "badge": "🟢 READY_TO_START"}


def engineer_result(task_id, engineer, result, evidence):
    result = result.upper() if isinstance(result, str) else ""
    if engineer not in DOMAIN_ENGINEERS or result not in ("IN_PROGRESS", "PASS", "FAIL"):
        raise ValueError("Only the 23 domain Engineers submit implementation results.")
    if result == "IN_PROGRESS":
        if not isinstance(evidence, dict) or not evidence.get("summary"):
            raise ValueError("IN_PROGRESS requires a structured progress summary.")
    else:
        evidence = validate_evidence(evidence, "Engineer")
    with connect() as db:
        s = load(db, task_id)
        if s["assessments"][engineer]["decision"] != "APPLICABLE":
            raise ValueError("Engineer is not APPLICABLE for implementation.")
        if s["clearances"][engineer]["status"] != "READY_TO_START":
            raise ValueError("Engineer has no READY_TO_START clearance. Check dependencies first.")
        if s["repair_owner"] and s["repair_owner"] != engineer:
            raise ValueError("Only the assigned repair owner may work while repair is open.")
        if s["status"] not in (
            "IMPLEMENTATION_READY", "IMPLEMENTATION_IN_PROGRESS", "REPAIR_REQUIRED"
        ):
            raise ValueError("Implementation gate is not open.")
        if s["status"] == "REPAIR_REQUIRED" and s["repair_owner"] != engineer:
            raise ValueError("Only the assigned repair owner may close this repair.")
        s["engineer_results"][engineer] = {
            "status": result, "evidence": evidence, "at": now()
        }
        s["history"].append({"event": "ENGINEER_" + result, "engineer": engineer, "at": now()})
        if result == "FAIL":
            s["repair_owner"], s["status"] = engineer, "REPAIR_REQUIRED"
            s["clearances"][engineer] = {"status": "READY_TO_START", "repair": True, "at": now()}
        elif result == "IN_PROGRESS":
            s["status"] = "REPAIR_REQUIRED" if s["repair_owner"] == engineer else "IMPLEMENTATION_IN_PROGRESS"
        else:
            s["repair_owner"] = None
            applicable = [n for n in DOMAIN_ENGINEERS if s["assessments"][n]["decision"] == "APPLICABLE"]
            if all(s["engineer_results"].get(n, {}).get("status") == "PASS" for n in applicable):
                # Any repair invalidates both previous QA approvals.
                for q in (QA_AUTO, QA_TEST):
                    s["qa"][q]["status"] = "PENDING"
                s["status"] = "QA_AUTOMATION_PENDING"
            else:
                s["status"] = "IMPLEMENTATION_IN_PROGRESS"
        save(db, s)
        return {
            "status": s["status"], "color": "red" if s["status"] == "REPAIR_REQUIRED" else ("green" if s["status"] == "TASK_PASS" else "yellow"),
            "repair_owner": s["repair_owner"], "badge": "🔴 REPAIR_REQUIRED" if s["status"] == "REPAIR_REQUIRED" else ("🟢 TASK_PASS" if s["status"] == "TASK_PASS" else "🟡 " + s["status"]),
            "next_required": QA_AUTO if s["status"] == "QA_AUTOMATION_PENDING" else None,
        }


def qa_result(task_id, engineer, result, evidence, defect_owner=""):
    result = result.upper() if isinstance(result, str) else ""
    if engineer not in (QA_AUTO, QA_TEST) or result not in ("PASS", "FAIL"):
        raise ValueError("Only the two QA Engineers submit QA PASS/FAIL.")
    evidence = validate_evidence(evidence, "QA")
    with connect() as db:
        s = load(db, task_id)
        expected = QA_AUTO if s["status"] == "QA_AUTOMATION_PENDING" else (
            QA_TEST if s["status"] == "QA_TESTING_PENDING" else None
        )
        if engineer != expected:
            raise ValueError("QA order/state violation; expected " + str(expected))
        s["qa"][engineer]["runs"].append({
            "status": result, "evidence": evidence, "at": now()
        })
        s["qa"][engineer]["status"] = result
        if result == "FAIL":
            if defect_owner not in DOMAIN_ENGINEERS or (
                s["assessments"][defect_owner]["decision"] != "APPLICABLE"
            ):
                raise ValueError("QA FAIL requires an APPLICABLE domain Engineer as repair owner.")
            s["repair_owner"], s["status"] = defect_owner, "REPAIR_REQUIRED"
            s["clearances"][defect_owner] = {"status": "READY_TO_START", "repair": True, "at": now()}
            s["history"].append({
                "event": "QA_FAIL_REPAIR_ASSIGNED", "qa_engineer": engineer,
                "repair_owner": defect_owner, "at": now()
            })
        elif engineer == QA_AUTO:
            s["status"] = "QA_TESTING_PENDING"
            s["history"].append({"event": "QA_AUTOMATION_PASS", "at": now()})
        else:
            s["status"] = "TASK_PASS"
            s["history"].append({"event": "TASK_PASS", "at": now()})
        save(db, s)
        return {
            "status": s["status"], "color": "red" if s["status"] == "REPAIR_REQUIRED" else ("green" if s["status"] == "TASK_PASS" else "yellow"),
            "repair_owner": s["repair_owner"], "badge": "🔴 REPAIR_REQUIRED" if s["status"] == "REPAIR_REQUIRED" else ("🟢 TASK_PASS" if s["status"] == "TASK_PASS" else "🟡 " + s["status"]),
            "next_required": QA_TEST if s["status"] == "QA_TESTING_PENDING" else None,
        }


def status(task_id):
    with connect() as db:
        return load(db, task_id)


def report(task_id):
    state = status(task_id)
    received = sum(x["decision"] != "PENDING" for x in state["assessments"].values())
    applicable = [n for n, x in state["assessments"].items() if x["decision"] == "APPLICABLE"]
    review_only = [n for n, x in state["assessments"].items() if x["decision"] == "REVIEW_ONLY"]
    not_applicable = [n for n, x in state["assessments"].items() if x["decision"] == "NOT_APPLICABLE"]
    rows = [
        {"item": "Assessment gate", "result": f"{received}/25", "status": "PASS" if received == 25 else "PENDING"},
        {"item": "APPLICABLE", "result": applicable, "status": "RECORDED" if received == 25 else "PENDING", "color": "green", "badge": "🟢 APPLICABLE"},
        {"item": "REVIEW_ONLY", "result": review_only, "status": "RECORDED" if received == 25 else "PENDING", "color": "blue", "badge": "🔵 REVIEW_ONLY"},
        {"item": "NOT_APPLICABLE", "result": not_applicable, "status": "RECORDED" if received == 25 else "PENDING", "color": "grey", "badge": "⚪ NOT_APPLICABLE"},
        {"item": "Implementation clearances", "result": state.get("clearances", {}), "status": "RECORDED"},
        {"item": "Engineer implementation", "result": state["engineer_results"], "status": "RECORDED"},
        {"item": "QA Automation", "result": state["qa"][QA_AUTO]["status"], "status": state["qa"][QA_AUTO]["status"], "color": "green" if state["qa"][QA_AUTO]["status"] == "PASS" else ("red" if state["qa"][QA_AUTO]["status"] == "FAIL" else "yellow")},
        {"item": "QA Testing", "result": state["qa"][QA_TEST]["status"], "status": state["qa"][QA_TEST]["status"], "color": "green" if state["qa"][QA_TEST]["status"] == "PASS" else ("red" if state["qa"][QA_TEST]["status"] == "FAIL" else "yellow")},
        {"item": "Repair owner", "result": state["repair_owner"], "status": "OPEN" if state["repair_owner"] else "NONE"},
        {"item": "Final task", "result": state["status"], "status": "PASS" if state["status"] == "TASK_PASS" else "NOT_PASS"},
    ]
    return {"task_id": task_id, "task": state["task"], "status": state["status"],
            "completion_table": rows, "history": state["history"]}


def main():
    p = argparse.ArgumentParser(description="Intelligent Brain workflow controller")
    sub = p.add_subparsers(dest="cmd", required=True)
    x = sub.add_parser("start")
    x.add_argument("--task", required=True)
    x.add_argument("--project-root", default="")
    x = sub.add_parser("assessment")
    for k in ("task-id", "engineer", "decision", "reason"):
        x.add_argument("--" + k, required=True)
    x.add_argument("--scope", default="")
    for k in ("findings", "risks", "dependencies", "recommendations"):
        x.add_argument("--" + k, default="[]")
    x.add_argument("--technical-plan", default="null")
    x = sub.add_parser("authorize")
    x.add_argument("--task-id", required=True)
    x.add_argument("--engineer", required=True)
    x = sub.add_parser("engineer-result")
    for k in ("task-id", "engineer", "result", "evidence"):
        x.add_argument("--" + k, required=True)
    x = sub.add_parser("qa-result")
    for k in ("task-id", "engineer", "result", "evidence"):
        x.add_argument("--" + k, required=True)
    x.add_argument("--defect-owner", default="")
    x = sub.add_parser("status")
    x.add_argument("--task-id", required=True)
    a = p.parse_args()
    try:
        if a.cmd == "start":
            out = start(a.task, a.project_root)
        elif a.cmd == "assessment":
            out = assessment(a.task_id, a.engineer, a.decision, a.reason, a.scope,
                json.loads(a.findings), json.loads(a.risks), json.loads(a.dependencies),
                json.loads(a.recommendations), json.loads(a.technical_plan))
        elif a.cmd == "authorize":
            out = authorize_deliverable(a.task_id, a.engineer)
        elif a.cmd == "engineer-result":
            out = engineer_result(a.task_id, a.engineer, a.result, json.loads(a.evidence))
        elif a.cmd == "qa-result":
            out = qa_result(a.task_id, a.engineer, a.result, json.loads(a.evidence), a.defect_owner)
        else:
            out = status(a.task_id)
        print(json.dumps(out, ensure_ascii=False, indent=2))
    except (ValueError, sqlite3.Error, json.JSONDecodeError) as e:
        print(json.dumps({"status": "error", "message": str(e)}, ensure_ascii=False))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
