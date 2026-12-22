"""Intelligent Brain: persistent, evidence-gated workflow controller.
The connected IDE AI Agent performs host-side dispatch and execution.
Brain records decisions and enforces gates; it does not execute project code.
"""
import argparse
import importlib.util
import json
import os
import re
import shutil
import sqlite3
import sys
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BRAIN_DIR = Path(__file__).resolve().parents[1]
TEAM_DIR = BRAIN_DIR.parent / "Engineer Team"
RUNTIME_DIR = Path(__file__).resolve().parent
DB_PATH = RUNTIME_DIR / "brain_tasks.sqlite3"
TOOLS_DIR = BRAIN_DIR.parent / "Tools"
TOOLS_REGISTRY = TOOLS_DIR / "Registry.json"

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


def canonical_engineer_name(value):
    """Normalize supported legacy display aliases to the fixed canonical roster."""
    aliases = {"Geospatial Systems Engineer": "Geospatial Engineer"}
    canonical = aliases.get(value, value) if isinstance(value, str) else ""
    if canonical not in ENGINEERS:
        raise ValueError("Unknown Engineer identity. Use one of the 25 canonical Engineer names.")
    return canonical


def engineer_folder_path(engineer):
    canonical = canonical_engineer_name(engineer)
    return TEAM_DIR / FOLDER_MAP.get(canonical, canonical)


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
        db.execute("""CREATE TABLE IF NOT EXISTS readiness_runs (
            run_id TEXT PRIMARY KEY, status TEXT NOT NULL, state_json TEXT NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS tool_requests (
            request_id TEXT PRIMARY KEY, status TEXT NOT NULL, state_json TEXT NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS readiness_cache (
            cache_key TEXT PRIMARY KEY, check_id TEXT NOT NULL,
            source_revision TEXT NOT NULL, environment_fingerprint TEXT NOT NULL,
            evidence_json TEXT NOT NULL, created_at TEXT NOT NULL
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


def _project_repair_owners(state):
    """Return the independent project repair owners, migrating legacy single-owner state."""
    owners = state.setdefault("repair_owners", {})
    legacy_owner = state.get("repair_owner")
    if legacy_owner in DOMAIN_ENGINEERS:
        owners.setdefault(legacy_owner, {"status": "REPAIR_REQUIRED"})
    return owners


def save(db, state):
    state["updated_at"] = now()
    changed = db.execute(
        "UPDATE tasks SET status=?, state_json=? WHERE task_id=?",
        (state["status"], json.dumps(state, ensure_ascii=False), state["task_id"]),
    ).rowcount
    if changed != 1:
        raise ValueError("Task state persistence failed.")


def validate_evidence(value: Any, label: str, allow_failed_checks: bool = False, allow_nonzero_exit: bool = False):
    if not isinstance(value, dict):
        raise ValueError(label + " evidence must be a structured JSON object.")
    if not isinstance(value.get("summary"), str) or not value["summary"].strip():
        raise ValueError(label + " evidence requires summary.")
    commands = value.get("commands")
    if not isinstance(commands, list) or not commands or not all(
        isinstance(x, str) and x.strip() for x in commands
    ):
        raise ValueError(label + " evidence requires actual executed commands.")
    if type(value.get("exit_code")) is not int or (
        value.get("exit_code") != 0 and not allow_nonzero_exit
    ):
        raise ValueError(label + " evidence requires a valid exit code; PASS evidence requires exit_code=0.")
    checks = value.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError(label + " evidence requires checks.")
    allowed_check_statuses = {"PASS", "FAIL"} if allow_failed_checks else {"PASS"}
    if any(not isinstance(x, dict) or x.get("status") not in allowed_check_statuses
           or not isinstance(x.get("name"), str) or not x["name"].strip()
           for x in checks):
        raise ValueError(label + " evidence contains a missing or disallowed check status.")
    artifacts = value.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts or not all(
        isinstance(x, str) and x.strip() for x in artifacts
    ):
        raise ValueError(label + " evidence requires real inspectable artifacts paths or URLs.")
    return value



def validate_manual_application_launch(details, label, executed_commands=None):
    """Require actual manual launch evidence whenever a desktop EXE target is discovered."""
    discovery = details.get("application_discovery")
    if not isinstance(discovery, dict) or discovery.get("complete") is not True:
        raise ValueError(label + " requires complete application discovery evidence.")
    targets = discovery.get("targets")
    searched = discovery.get("searched_paths")
    if not isinstance(targets, list) or not isinstance(searched, list) or not searched:
        raise ValueError(label + " requires discovered targets and searched paths.")
    assessment = details.get("qa_assessment")
    if (not isinstance(assessment, dict) or assessment.get("decision") != "APPLICABLE"
            or not isinstance(assessment.get("reason"), str) or not assessment["reason"].strip()):
        raise ValueError(label + " PASS requires an APPLICABLE QA scope decision and reason.")
    desktop_targets = []
    for target in targets:
        if not isinstance(target, dict):
            continue
        path = target.get("path") or target.get("executable") or target.get("target_path") or ""
        kind = str(target.get("kind", target.get("type", ""))).lower()
        if (isinstance(path, str) and path.lower().endswith(".exe")) or kind in ("desktop", "desktop_app", "windows_executable", "exe"):
            desktop_targets.append(path)
    if not desktop_targets:
        return {"desktop_target_found": False, "launch_required": False}
    launch = details.get("application_launch")
    if not isinstance(launch, dict) or launch.get("status") != "PASS":
        raise ValueError(label + " discovered a desktop EXE; QA Testing must launch it successfully before PASS.")
    target_path = launch.get("target_path")
    if target_path not in desktop_targets:
        raise ValueError(label + " launch evidence must identify one of the discovered desktop EXE targets.")
    if not isinstance(launch.get("command"), str) or not launch["command"].strip():
        raise ValueError(label + " launch evidence requires the actual launch command.")
    if not isinstance(executed_commands, list) or launch["command"] not in executed_commands:
        raise ValueError(label + " actual launch command must also appear in the executed command evidence.")
    artifacts = launch.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts or not all(isinstance(x, str) and x.strip() for x in artifacts):
        raise ValueError(label + " launch evidence requires inspectable application/log artifacts.")
    checks = launch.get("manual_checks")
    if not isinstance(checks, list) or not checks or any(
        not isinstance(item, dict) or item.get("status") != "PASS"
        or not isinstance(item.get("name"), str) or not item["name"].strip()
        for item in checks
    ):
        raise ValueError(label + " requires named PASS manual checks for the launched application.")
    return {"desktop_target_found": True, "launch_required": True, "target_path": target_path}

def validate_brain_readiness_evidence(evidence, label, required_check_ids, require_test_suites=False):
    """Require executable command results and named evidence for Brain-owned readiness gates."""
    evidence = validate_evidence(evidence, label)
    details = evidence.get("details")
    if not isinstance(details, dict):
        raise ValueError(label + " requires structured details.")
    checks = details.get("verification_checks")
    if not isinstance(checks, list):
        raise ValueError(label + " requires named verification_checks.")
    indexed = {}
    for item in checks:
        if not isinstance(item, dict):
            raise ValueError(label + " verification check must be an object.")
        check_id = item.get("id")
        if not isinstance(check_id, str) or not check_id.strip() or check_id in indexed:
            raise ValueError(label + " verification check IDs must be unique and non-empty.")
        proof_refs = item.get("evidence")
        if (item.get("status") != "PASS" or not isinstance(proof_refs, list)
                or not proof_refs or any(not isinstance(ref, str) or not ref.strip() for ref in proof_refs)):
            raise ValueError(label + " check " + check_id + " requires PASS and inspectable evidence.")
        indexed[check_id] = item
    missing = [check_id for check_id in required_check_ids if check_id not in indexed]
    if missing:
        raise ValueError(label + " is missing verified checks: " + ", ".join(missing))
    if require_test_suites:
        suites = details.get("test_suites")
        if not isinstance(suites, list) or not suites:
            raise ValueError(label + " requires actual Brain test-suite results.")
        for suite in suites:
            if (not isinstance(suite, dict) or not isinstance(suite.get("suite"), str)
                    or not suite["suite"].strip() or type(suite.get("total")) is not int
                    or suite["total"] <= 0 or type(suite.get("passed")) is not int
                    or type(suite.get("failed")) is not int or type(suite.get("errors")) is not int
                    or type(suite.get("exit_code")) is not int or suite["exit_code"] != 0
                    or suite["passed"] != suite["total"] or suite["failed"] != 0
                    or suite["errors"] != 0):
                raise ValueError(label + " requires every Brain test suite to pass with zero failures/errors.")
    return evidence


def start(task, project_root=""):
    if not isinstance(task, str) or not task.strip():
        raise ValueError("Task cannot be empty.")
    missing = [n for n in ENGINEERS if not engineer_folder_path(n).is_dir()]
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
        "repair_owner": None, "repair_owners": {},
        "history": [{"event": "TASK_CREATED", "at": stamp}],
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
        evidence = validate_evidence(
            evidence, "Engineer",
            allow_failed_checks=(result == "FAIL"),
            allow_nonzero_exit=(result == "FAIL"),
        )
    with connect() as db:
        s = load(db, task_id)
        owners = _project_repair_owners(s)
        if s.get("repair_owner") == "Intelligent Brain":
            raise ValueError("Brain-owned system recovery must finish before project Engineers resume.")
        if s["assessments"][engineer]["decision"] != "APPLICABLE":
            raise ValueError("Engineer is not APPLICABLE for implementation.")
        if s["clearances"][engineer]["status"] != "READY_TO_START":
            raise ValueError("Engineer has no READY_TO_START clearance. Check dependencies first.")
        if engineer in owners and s["clearances"][engineer]["status"] != "READY_TO_START":
            raise ValueError("Assigned repair owner has no active repair clearance.")
        if s["status"] not in (
            "IMPLEMENTATION_READY", "IMPLEMENTATION_IN_PROGRESS", "REPAIR_REQUIRED"
        ):
            raise ValueError("Implementation gate is not open.")
        previous = s["engineer_results"].get(engineer, {})
        runs = list(previous.get("runs", []))
        if previous and not runs:
            runs.append({
                "status": previous.get("status", "UNKNOWN"),
                "evidence": previous.get("evidence", {}),
                "at": previous.get("at"),
            })
        current_run = {"status": result, "evidence": evidence, "at": now()}
        runs.append(current_run)
        s["engineer_results"][engineer] = {
            **current_run, "runs": runs
        }
        s["history"].append({"event": "ENGINEER_" + result, "engineer": engineer, "at": now()})
        if result == "FAIL":
            owners[engineer] = {"status": "REPAIR_REQUIRED", "failure_at": now()}
            s["repair_owner"] = engineer if len(owners) == 1 else None
            s["status"] = "REPAIR_REQUIRED"
            s["clearances"][engineer] = {"status": "READY_TO_START", "repair": True, "at": now()}
        elif result == "IN_PROGRESS":
            s["status"] = "REPAIR_REQUIRED" if owners else "IMPLEMENTATION_IN_PROGRESS"
        else:
            owners.pop(engineer, None)
            s["repair_owner"] = next(iter(owners)) if len(owners) == 1 else None
            applicable = [n for n in DOMAIN_ENGINEERS if s["assessments"][n]["decision"] == "APPLICABLE"]
            if owners:
                s["status"] = "REPAIR_REQUIRED"
            elif all(s["engineer_results"].get(n, {}).get("status") == "PASS" for n in applicable):
                # Any repair invalidates both previous QA approvals.
                for q in (QA_AUTO, QA_TEST):
                    s["qa"][q]["status"] = "PENDING"
                s["status"] = "QA_AUTOMATION_PENDING"
            else:
                s["status"] = "IMPLEMENTATION_IN_PROGRESS"
        save(db, s)
        return {
            "status": s["status"], "color": "red" if s["status"] == "REPAIR_REQUIRED" else ("green" if s["status"] == "TASK_PASS" else "yellow"),
            "repair_owner": s["repair_owner"], "repair_owners": sorted(owners),
            "badge": "🔴 REPAIR_REQUIRED" if s["status"] == "REPAIR_REQUIRED" else ("🟢 TASK_PASS" if s["status"] == "TASK_PASS" else "🟡 " + s["status"]),
            "next_required": QA_AUTO if s["status"] == "QA_AUTOMATION_PENDING" else None,
        }


def qa_result(task_id, engineer, result, evidence, defect_owner="", defect_scope="PROJECT"):
    result = result.upper() if isinstance(result, str) else ""
    if engineer not in (QA_AUTO, QA_TEST) or result not in ("PASS", "FAIL"):
        raise ValueError("Only the two QA Engineers submit QA PASS/FAIL.")
    evidence = validate_evidence(
        evidence, "QA", allow_failed_checks=(result == "FAIL"),
        allow_nonzero_exit=(result == "FAIL")
    )
    if engineer == QA_TEST and result == "PASS":
        details = evidence.get("details")
        if not isinstance(details, dict):
            raise ValueError("QA Testing PASS requires structured manual application discovery details.")
        validate_manual_application_launch(details, "QA Testing", evidence.get("commands"))
    with connect() as db:
        s = load(db, task_id)
        owners = _project_repair_owners(s)
        expected = QA_AUTO if s["status"] == "QA_AUTOMATION_PENDING" else (
            QA_TEST if s["status"] == "QA_TESTING_PENDING" else None
        )
        if engineer != expected:
            raise ValueError("QA order/state violation; expected " + str(expected))
        s["qa"][engineer]["runs"].append({
            "status": result, "evidence": evidence, "at": now(),
            "defect_scope": defect_scope,
            "defect_owner": ("Intelligent Brain" if result == "FAIL" and
                             isinstance(defect_scope, str) and defect_scope.upper() == "SYSTEM"
                             else defect_owner if result == "FAIL" else None),
        })
        s["qa"][engineer]["status"] = result
        if result == "FAIL":
            defect_scope = defect_scope.upper() if isinstance(defect_scope, str) else ""
            if defect_scope == "SYSTEM":
                s["repair_owner"] = "Intelligent Brain"
                s["status"] = "SYSTEM_RECOVERY_REQUIRED"
                s["system_recovery"] = {
                    "status": "PENDING", "failure_evidence": evidence,
                    "attempts": [], "execution_actor": "Connected IDE AI Agent",
                }
                s["history"].append({
                    "event": "QA_FAIL_SYSTEM_RECOVERY_ASSIGNED", "qa_engineer": engineer,
                    "repair_owner": "Intelligent Brain", "execution_actor": "Connected IDE AI Agent", "at": now()
                })
            elif defect_scope == "PROJECT":
                if defect_owner not in DOMAIN_ENGINEERS or (
                    s["assessments"][defect_owner]["decision"] != "APPLICABLE"
                ):
                    raise ValueError("Project QA FAIL requires an APPLICABLE Domain Engineer as repair owner.")
                owners[defect_owner] = {"status": "REPAIR_REQUIRED", "failure_at": now(), "source": "QA"}
                s["repair_owner"], s["status"] = defect_owner, "REPAIR_REQUIRED"
                s["clearances"][defect_owner] = {"status": "READY_TO_START", "repair": True, "at": now()}
                s["history"].append({
                    "event": "QA_FAIL_REPAIR_ASSIGNED", "qa_engineer": engineer,
                    "repair_owner": defect_owner, "at": now()
                })
            else:
                raise ValueError("defect_scope must be PROJECT or SYSTEM.")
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


def system_recovery_result(task_id, result, evidence):
    """Record Brain-owned system recovery performed by the connected IDE AI Agent."""
    result = result.upper() if isinstance(result, str) else ""
    if result not in ("IN_PROGRESS", "PASS", "FAIL", "BLOCKED"):
        raise ValueError("System recovery result must be IN_PROGRESS, PASS, FAIL or BLOCKED.")
    if not isinstance(evidence, dict) or not isinstance(evidence.get("summary"), str) or not evidence["summary"].strip():
        raise ValueError("System recovery evidence requires a non-empty summary.")
    artifacts = evidence.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts or not all(isinstance(x, str) and x.strip() for x in artifacts):
        raise ValueError("System recovery evidence requires inspectable artifact paths or URLs.")
    if result == "PASS":
        evidence = validate_evidence(evidence, "System recovery")
    if result == "BLOCKED" and evidence.get("external_blocker_proven") is not True:
        raise ValueError("BLOCKED requires evidence proving a genuine external blocker.")
    with connect() as db:
        state = load(db, task_id)
        if state.get("repair_owner") != "Intelligent Brain" or state.get("status") not in (
            "SYSTEM_RECOVERY_REQUIRED", "SYSTEM_RECOVERY_IN_PROGRESS", "SYSTEM_RECOVERY_BLOCKED"
        ):
            raise ValueError("No Brain-owned system recovery is currently open.")
        recovery = state.setdefault("system_recovery", {"attempts": []})
        recovery.setdefault("attempts", []).append({"result": result, "evidence": evidence, "at": now()})
        recovery["status"] = result
        if result == "IN_PROGRESS":
            state["status"] = "SYSTEM_RECOVERY_IN_PROGRESS"
        elif result == "FAIL":
            state["status"] = "SYSTEM_RECOVERY_REQUIRED"
        elif result == "BLOCKED":
            state["status"] = "SYSTEM_RECOVERY_BLOCKED"
        else:
            state["repair_owner"] = None
            for qa_engineer in (QA_AUTO, QA_TEST):
                state["qa"][qa_engineer]["status"] = "PENDING"
            state["status"] = "QA_AUTOMATION_PENDING"
        state["history"].append({
            "event": "SYSTEM_RECOVERY_" + result,
            "repair_owner": "Intelligent Brain",
            "execution_actor": "Connected IDE AI Agent",
            "at": now(),
        })
        save(db, state)
        return {
            "status": state["status"],
            "repair_owner": state.get("repair_owner"),
            "system_recovery": recovery,
            "next_required": QA_AUTO if result == "PASS" else "Intelligent Brain",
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
    active_repair_owners = (
        ["Intelligent Brain"] if state.get("repair_owner") == "Intelligent Brain"
        else sorted(_project_repair_owners(state))
    )
    rows = [
        {"item": "Assessment gate", "result": f"{received}/25", "status": "PASS" if received == 25 else "PENDING"},
        {"item": "APPLICABLE", "result": applicable, "status": "RECORDED" if received == 25 else "PENDING", "color": "green", "badge": "🟢 APPLICABLE"},
        {"item": "REVIEW_ONLY", "result": review_only, "status": "RECORDED" if received == 25 else "PENDING", "color": "blue", "badge": "🔵 REVIEW_ONLY"},
        {"item": "NOT_APPLICABLE", "result": not_applicable, "status": "RECORDED" if received == 25 else "PENDING", "color": "grey", "badge": "⚪ NOT_APPLICABLE"},
        {"item": "Implementation clearances", "result": state.get("clearances", {}), "status": "RECORDED"},
        {"item": "Engineer implementation", "result": state["engineer_results"], "status": "RECORDED"},
        {"item": "QA Automation", "result": state["qa"][QA_AUTO]["status"], "status": state["qa"][QA_AUTO]["status"], "color": "green" if state["qa"][QA_AUTO]["status"] == "PASS" else ("red" if state["qa"][QA_AUTO]["status"] == "FAIL" else "yellow")},
        {"item": "QA Testing", "result": state["qa"][QA_TEST]["status"], "status": state["qa"][QA_TEST]["status"], "color": "green" if state["qa"][QA_TEST]["status"] == "PASS" else ("red" if state["qa"][QA_TEST]["status"] == "FAIL" else "yellow")},
        {"item": "Repair owners", "result": active_repair_owners, "status": "OPEN" if active_repair_owners else "NONE"},
        {"item": "Intelligent Brain system recovery", "result": state.get("system_recovery", {}).get("status", "NOT_REQUIRED"), "status": state.get("system_recovery", {}).get("status", "NOT_REQUIRED")},
        {"item": "Final task", "result": state["status"], "status": "PASS" if state["status"] == "TASK_PASS" else "NOT_PASS"},
    ]
    engineer_summary = []
    for name in ENGINEERS:
        assessment_record = state["assessments"].get(name, {})
        implementation = state.get("engineer_results", {}).get(name, {})
        engineer_summary.append({
            "engineer": name,
            "assessment_decision": assessment_record.get("decision", "PENDING"),
            "assessment_findings": assessment_record.get("findings", []),
            "assessment_risks": assessment_record.get("risks", []),
            "improvement_proposals": assessment_record.get("recommendations", []),
            "implementation_status": implementation.get("status", "NOT_STARTED"),
            "implementation_evidence": implementation.get("evidence", {}),
        })
    qa_summary = {
        name: {"status": record.get("status", "PENDING"), "runs": record.get("runs", [])}
        for name, record in state.get("qa", {}).items()
    }
    execution_evidence = []
    problem_evidence = []
    repair_evidence = []
    for name, result_record in state.get("engineer_results", {}).items():
        evidence = result_record.get("evidence", {})
        runs = result_record.get("runs", []) or [{
            "status": result_record.get("status"), "evidence": evidence,
            "at": result_record.get("at")
        }]
        failed_before = False
        for run in runs:
            run_evidence = run.get("evidence", {})
            if isinstance(run_evidence, dict):
                metrics = run_evidence.get("execution_summary", [])
                if isinstance(metrics, list):
                    execution_evidence.extend(metrics)
            if run.get("status") == "FAIL":
                failed_before = True
                problem_evidence.append({
                    "owner": name, "source": "ENGINEER", "evidence": run_evidence
                })
            elif failed_before and run.get("status") == "PASS":
                repair_evidence.append({
                    "owner": name, "source": "ENGINEER_REPAIR", "evidence": run_evidence
                })
    for name, qa_record in qa_summary.items():
        qa_failure_seen = False
        for run in qa_record.get("runs", []):
            evidence = run.get("evidence", {})
            if isinstance(evidence, dict):
                metrics = evidence.get("execution_summary", [])
                if isinstance(metrics, list):
                    execution_evidence.extend(metrics)
                if run.get("status") == "FAIL":
                    qa_failure_seen = True
                    problem_evidence.append({
                        "owner": run.get("defect_owner") or state.get("repair_owner") or "UNASSIGNED",
                        "source": name, "scope": run.get("defect_scope", "UNKNOWN"),
                        "evidence": evidence
                    })
                elif run.get("status") == "PASS" and qa_failure_seen:
                    repair_evidence.append({
                        "owner": run.get("defect_owner") or name,
                        "source": name + "_RETEST", "evidence": evidence
                    })
    if state.get("system_recovery"):
        recovery = state["system_recovery"]
        problem_evidence.append({
            "owner": "Intelligent Brain",
            "source": "SYSTEM_RECOVERY",
            "evidence": recovery.get("failure_evidence", recovery),
        })
        if recovery.get("status") == "PASS" and recovery.get("attempts"):
            repair_evidence.append({
                "owner": "Intelligent Brain",
                "source": "SYSTEM_RECOVERY_RETEST",
                "evidence": recovery["attempts"][-1],
            })
    suggestion_sources = []
    for name, assessment_record in state["assessments"].items():
        for suggestion in assessment_record.get("recommendations", []):
            suggestion_sources.append({"engineer": name, "suggestion": suggestion})
    return {
        "task_id": task_id,
        "task": state["task"],
        "status": state["status"],
        "completion_table": rows,
        "final_report_requirement": {
            "required": True,
            "generator": "Intelligent Agent",
            "timing": "MANDATORY_FINAL_STEP_AFTER_TASK_EXECUTION",
            "format": "ONE_CONSOLIDATED_TASK_FINAL_REPORT_TABLE",
            "include_all_details_in_table": True,
            "include_actual_status_and_evidence": True,
            "preserve_unresolved_blockers": True,
            "no_separate_narrative_report": True,
            "instruction": (
                "At the end of every task execution, after implementation, repairs, retests and "
                "applicable QA have either completed or reached a genuine blocked/stopped state, "
                "the Intelligent Agent MUST use this report data to generate exactly one complete "
                "Task Final Report table. Put every relevant task detail, Engineer assessment and "
                "implementation result, QA result, repair, test evidence, changed file, blocker and "
                "final status inside that table. Generate the table for PASS, FAIL, BLOCKED and "
                "incomplete/stopped outcomes; never omit it and never claim unresolved work passed. "
                "The Intelligent Agent, not the Brain, renders the final user-facing table."
            ),
        },
        "history": state["history"],
        "report_data": {
            "existing_feature_sources": {
                name: state["assessments"].get(name, {}).get("findings", [])
                for name in ENGINEERS
            },
            "update_feature_prompt": state["task"],
            "engineer_summary": engineer_summary,
            "testing_summary": qa_summary,
            "repair_owners": active_repair_owners,
            "execution_summary": execution_evidence,
            "problem_evidence": problem_evidence,
            "repair_evidence": repair_evidence,
            "suggestion_sources": suggestion_sources,
            "raw_assessments": state["assessments"],
            "raw_engineer_results": state.get("engineer_results", {}),
            "raw_qa_results": qa_summary,
            "system_recovery": state.get("system_recovery"),
            "reporting_contract": "MANDATORY: Intelligent Agent must render exactly one consolidated Task Final Report table as the final user-facing output at the end of every task, including PASS, FAIL, BLOCKED or incomplete/stopped outcomes. All relevant details belong inside that one table. Use actual evidence, mark unavailable values, preserve unresolved blockers, never invent metrics, and do not claim unresolved problems are solved. The Brain supplies structured report data; Intelligent Agent generates and renders the table. Follow the protected AGENTS.md report content requirements without modifying AGENTS.md."
        },
    }



READINESS_CHECKS = [
    {
        "id": "mcp_live_connection",
        "title": "MCP live connection and tool invocation",
        "owner": "Connected IDE AI Agent",
        "action": "Verify the MCP process, live handshake, discovered tool list, and invoke the Brain health tool successfully.",
    },
    {
        "id": "workspace_environment",
        "title": "Workspace identity, paths and permissions",
        "owner": "Connected IDE AI Agent",
        "action": "Verify the actual workspace root, expected Intelligent Agent paths, Python runtime, read/write scope and protected-file boundaries.",
    },
    {
        "id": "brain_runtime",
        "title": "Intelligent Brain runtime and API",
        "owner": "Intelligent Brain",
        "action": "Verify Brain imports, API health, persistent state initialization, task intake and readiness state/report paths without creating a development task.",
    },
    {
        "id": "internal_verification",
        "title": "Brain internal verification and governance",
        "owner": "Intelligent Brain",
        "action": "Exercise the real runtime checks for configuration, evidence validation, state persistence, workflow gates and recovery ownership.",
    },
    {
        "id": "brain_autonomous_evolution",
        "title": "Brain Autonomous Evolution lifecycle",
        "owner": "Intelligent Brain",
        "action": "Run the Autonomous Evolution unit suite, verify the persistent Evolution Manager, exercise Brain capability discovery and proposal planning through a non-persistent dry run, validate the 25/25 assessment gate and both QA gates, and confirm evolution MCP tools are discoverable and callable. Do not register a new capability or modify product/application source during READINESS_ONLY.",
    },
    {
        "id": "engineer_profiles",
        "title": "All 25 Engineer profiles",
        "owner": "Connected IDE AI Agent",
        "action": "Verify exactly 25 canonical Engineer profiles and each profile's instruction/capability entry points.",
    },
    {
        "id": "engineer_team_activation",
        "title": "Parallel READINESS_ONLY inspection by all 25 Engineers",
        "owner": "Connected IDE AI Agent",
        "action": "Dispatch all 25 Engineers concurrently for read-only domain inspections. Collect 25 distinct reports; no product implementation.",
    },
    {
        "id": "engineer_autonomous_evolution",
        "title": "Autonomous capability discovery and safe evolution probe by all 25 Engineers",
        "owner": "Connected IDE AI Agent",
        "action": "Collect one independent evolution probe from every Engineer. Each Engineer must inspect its own capability gaps, decide whether a genuine improvement is needed, and demonstrate its discovery/validation workflow through a non-persistent dry run or evidence-backed NO_GAP result. Do not change product files, permissions or permanent Engineer capabilities during READINESS_ONLY.",
    },
    {
        "id": "tool_management",
        "title": "Engineer-driven shared tool discovery and verification",
        "owner": "Intelligent Brain",
        "action": "Collect tool needs independently from all 25 Engineers. Reuse available tools; install only missing task-relevant tools requested by an Engineer into the shared Tools folder, then verify each installed tool through an actual invocation. No global mandatory tool list.",
    },
    {
        "id": "file_ownership_cleanliness",
        "title": "Engineer-led project structure, file ownership and cleanliness audit",
        "owner": "Architecture Engineer",
        "supporting_owners": ["Governance Engineer", "Sustaining Engineer"],
        "action": "Architecture Engineer inspects the actual VS Code project structure, source/configuration placement, file ownership, approved paths and root cleanliness. Governance Engineer independently verifies protected-file boundaries, including that AGENTS.md remains unchanged. Sustaining Engineer checks project hygiene and unnecessary/generated artifacts. The Engineers report findings and evidence; Intelligent Brain only validates report completeness, ownership metadata and evidence references. Brain must not browse, inspect, classify or repair project files.",
    },
    {
        "id": "qa_automation",
        "title": "QA Automation framework tests",
        "owner": "QA Automation Engineer",
        "action": "Discover and run the complete relevant Intelligent Agent test suites. A PASS requires every executed suite to have exit_code=0, failed=0 and errors=0, with internally consistent test counts and inspectable logs. Diagnose and route every failure; never convert failed or errored tests into PASS.",
    },
    {
        "id": "qa_testing_build",
        "title": "QA Testing and existing application artifacts",
        "owner": "QA Testing Engineer",
        "action": "Inspect the actual project and independently decide which QA Testing activities are relevant. Discover existing source, tests, build definitions and runnable targets where applicable. Perform safe, relevant, authorized verification. If a relevant desktop application has a runnable EXE/build target, QA Testing must launch it and complete manual startup/UI/workflow checks. If no runnable target exists, or launch is genuinely unsafe, unavailable or irrelevant, use NOT_APPLICABLE only with a reason and complete discovery evidence. Never build or generate product files during READINESS_ONLY.",
    },
    {
        "id": "system_integration",
        "title": "End-to-end Intelligent System integration",
        "owner": "Connected IDE AI Agent",
        "action": "Execute a real, evidence-backed communication test across MCP Server, Intelligent Brain, Intelligent Agent, all 25 Engineer reports, QA Automation, QA Testing and consolidated reporting. Verify each required request/response handoff in one correlated session. This tests component-to-component communication, not merely that each component works alone. Do not modify product files.",
    },
    {
        "id": "failure_recovery",
        "title": "Controlled failure detection, ownership routing and retest",
        "owner": "Intelligent Brain",
        "action": "In an isolated Intelligent Agent test fixture only, run controlled simulations for a project QA defect and an Intelligent Agent system failure. Verify detection, correct owner routing, recovery handoff, successful retest and preserved unrelated PASS evidence. Do not inject faults into or modify the real product project; do not claim recovery from a simulation as proof of live host recovery.",
    },
]


READINESS_DEPENDENCIES = {
    "mcp_live_connection": [],
    "workspace_environment": ["mcp_live_connection"],
    "brain_runtime": ["mcp_live_connection"],
    "internal_verification": ["brain_runtime"],
    "brain_autonomous_evolution": ["internal_verification"],
    "engineer_profiles": ["workspace_environment"],
    "engineer_team_activation": ["engineer_profiles"],
    "engineer_autonomous_evolution": ["engineer_team_activation"],
    "tool_management": ["engineer_team_activation"],
    "file_ownership_cleanliness": ["engineer_team_activation"],
    "qa_automation": ["brain_runtime", "internal_verification"],
    "qa_testing_build": ["workspace_environment", "engineer_team_activation"],
    "system_integration": [
        "mcp_live_connection", "brain_runtime", "internal_verification",
        "engineer_team_activation", "qa_automation", "qa_testing_build"
    ],
    "failure_recovery": ["system_integration"],
}


def readiness_plan():
    """Create a fresh persisted READINESS_ONLY run; never creates a development task."""
    run_id = uuid.uuid4().hex
    stamp = now()
    state = {
        "schema_version": 2,
        "run_id": run_id,
        "mode": "READINESS_ONLY",
        "status": "IN_PROGRESS",
        "created_at": stamp,
        "updated_at": stamp,
        "checks": [
            {**item, "depends_on": READINESS_DEPENDENCIES.get(item["id"], []),
             "status": "PENDING", "attempts": []}
            for item in READINESS_CHECKS
        ],
        "dispatched": [],
        "history": [{"event": "READINESS_PLAN_GENERATED", "at": stamp}],
    }
    with connect() as db:
        db.execute("INSERT INTO readiness_runs VALUES (?,?,?)",
                   (run_id, state["status"], json.dumps(state, ensure_ascii=False)))
        db.execute("INSERT OR REPLACE INTO readiness_runs VALUES ('ACTIVE',?,?)",
                   (state["status"], json.dumps(state, ensure_ascii=False)))
    return {
        "run_id": run_id,
        "mode": "READINESS_ONLY",
        "status": state["status"],
        "execution_mode": "PLAN_ONLY",
        "checks": state["checks"],
        "next_command": "python \"Intelligent Agent/Intelligent Brain/Runtime/Brain.py\" --readiness-next",
        "safety": {
            "development_task_created": False,
            "product_source_changes_allowed": False,
            "protected_files": ["AGENTS.md"],
        },
    }


def ensure_readiness_plan():
    """Return the active incomplete readiness run, or create a fresh startup run."""
    with connect() as db:
        row = db.execute("SELECT state_json FROM readiness_runs WHERE run_id='ACTIVE'").fetchone()
        if row is not None:
            state = json.loads(row["state_json"])
            if state.get("status") not in ("READY", "NOT_READY", "COMPLETE"):
                return {
                    "run_id": state["run_id"], "mode": "READINESS_ONLY",
                    "status": state["status"], "execution_mode": "RESUME_EXISTING",
                    "checks": state["checks"], "created": False,
                }
    result = readiness_plan()
    result["created"] = True
    result["execution_mode"] = "AUTO_START"
    return result


def _normalize_readiness_state(state):
    """Validate persisted readiness state and safely migrate missing legacy fields."""
    if not isinstance(state, dict):
        raise ValueError("Persisted readiness state is invalid: expected a JSON object.")
    run_id = state.get("run_id")
    if not isinstance(run_id, str) or not run_id.strip():
        raise ValueError("Persisted readiness state is invalid: run_id is missing.")
    if state.get("mode") != "READINESS_ONLY":
        raise ValueError("Persisted readiness state has an unsupported mode.")
    schema_version = state.get("schema_version", 1)
    if type(schema_version) is not int or schema_version < 1 or schema_version > 2:
        raise ValueError("Persisted readiness state has an unsupported schema version.")
    checks = state.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError("Persisted readiness state is invalid: checks must be a non-empty list.")
    allowed_statuses = {"PENDING", "PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}
    seen_ids = set()
    migrated_checks = []
    changed = schema_version != 2
    for check in checks:
        if not isinstance(check, dict):
            raise ValueError("Persisted readiness state contains a non-object check.")
        check_id = check.get("id")
        if not isinstance(check_id, str) or not check_id.strip() or check_id in seen_ids:
            raise ValueError("Persisted readiness state contains a missing or duplicate check ID.")
        seen_ids.add(check_id)
        if check.get("status") not in allowed_statuses:
            raise ValueError("Persisted readiness state has an invalid status for check " + check_id + ".")
        if "attempts" not in check:
            check["attempts"] = []
            migrated_checks.append(check_id)
            changed = True
        elif not isinstance(check["attempts"], list):
            raise ValueError(
                "Persisted readiness state is malformed: attempts for " + check_id +
                " must be a list; existing evidence was preserved."
            )
        for index, attempt in enumerate(check["attempts"]):
            if (not isinstance(attempt, dict)
                    or attempt.get("result") not in allowed_statuses
                    or not isinstance(attempt.get("evidence"), dict)
                    or not isinstance(attempt.get("at"), str)):
                raise ValueError(
                    "Persisted readiness state contains a malformed attempt for " +
                    check_id + " at index " + str(index) + "; existing evidence was preserved."
                )
    dispatched = state.get("dispatched")
    if dispatched is None:
        state["dispatched"] = []
        changed = True
    elif (not isinstance(dispatched, list)
          or any(not isinstance(x, str) or x not in seen_ids for x in dispatched)):
        raise ValueError("Persisted readiness state is malformed: dispatched contains invalid check IDs.")
    history = state.get("history")
    if history is None:
        state["history"] = []
        changed = True
    elif not isinstance(history, list) or any(not isinstance(x, dict) for x in history):
        raise ValueError("Persisted readiness state is malformed: history must be a list of event objects.")
    if changed:
        state["schema_version"] = 2
        state["history"].append({
            "event": "READINESS_STATE_SCHEMA_MIGRATED",
            "added_attempt_lists": migrated_checks,
            "at": now(),
        })
    return state, changed


def _active_readiness(db):
    row = db.execute("SELECT state_json FROM readiness_runs WHERE run_id='ACTIVE'").fetchone()
    if row is None:
        raise ValueError("No active readiness run. Generate one with --readiness-plan.")
    try:
        state = json.loads(row["state_json"])
    except (TypeError, json.JSONDecodeError) as exc:
        raise ValueError("Persisted readiness state cannot be decoded; state was not overwritten.") from exc
    state, migrated = _normalize_readiness_state(state)
    if migrated:
        _save_readiness(db, state)
    return state


def _save_readiness(db, state):
    state, _ = _normalize_readiness_state(state)
    state["updated_at"] = now()
    raw = json.dumps(state, ensure_ascii=False)
    changed = db.execute(
        "UPDATE readiness_runs SET status=?, state_json=? WHERE run_id=?",
        (state["status"], raw, state["run_id"]),
    ).rowcount
    if changed != 1:
        raise ValueError("Readiness state persistence failed: the active run record is missing.")
    db.execute("INSERT OR REPLACE INTO readiness_runs VALUES ('ACTIVE',?,?)",
               (state["status"], raw))


def _autonomous_recovery_plan(checks):
    """Load the Brain-owned recovery capability and analyze persisted failures."""
    capability_path = BRAIN_DIR / "Capabilities" / "Autonomous_System_Recovery.py"
    if not capability_path.is_file():
        raise RuntimeError("Autonomous System Recovery capability is missing.")
    spec = importlib.util.spec_from_file_location("intelligent_brain_autonomous_recovery", capability_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Autonomous System Recovery capability cannot be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if getattr(module, "CAPABILITY", None) != "Autonomous_System_Recovery" or getattr(module, "DOMAIN", None) != "Intelligent Brain":
        raise RuntimeError("Autonomous System Recovery capability identity validation failed.")
    return module.analyze_failure({"failed_checks": checks})


def readiness_next():
    """Return all dependency-ready checks as one parallel wave plus any required recovery work."""
    with connect() as db:
        state = _active_readiness(db)
        failed = [c for c in state["checks"] if c["status"] == "FAIL"]
        blocked = [c for c in state["checks"] if c["status"] == "BLOCKED"]
        dispatched = set(state.setdefault("dispatched", []))
        check_map = {c["id"]: c for c in state["checks"]}

        recovery_items = failed + blocked
        for item in recovery_items:
            dispatched.add(item["id"])

        actions = []
        for item in state["checks"]:
            if item["status"] != "PENDING" or item["id"] in dispatched:
                continue
            dependencies = item.get("depends_on", [])
            dependency_states = [check_map.get(dep, {}).get("status") for dep in dependencies]
            if all(value in ("PASS", "NOT_APPLICABLE") for value in dependency_states):
                actions.append({
                    "check_id": item["id"], "title": item["title"],
                    "owner": item["owner"],
                    "supporting_owners": item.get("supporting_owners", []),
                    "source_engineer": item.get("source_engineer"),
                    "dynamic": item.get("dynamic", False),
                    "evidence_refs": item.get("evidence_refs", []),
                    "action": item["action"],
                    "depends_on": dependencies,
                })
                dispatched.add(item["id"])

        state["dispatched"] = sorted(dispatched)
        if failed or blocked:
            recovery_inputs = []
            for check in recovery_items:
                attempts = check.get("attempts", [])
                latest = attempts[-1].get("evidence", {}) if attempts else {}
                recovery_inputs.append({
                    "check_id": check["id"], "owner": check["owner"],
                    "result": check["status"], "attempts": attempts,
                    "latest_evidence": latest,
                })
            recovery = _autonomous_recovery_plan(recovery_inputs) if failed else {
                "status": "EXTERNAL_BLOCKER_REVIEW",
                "blocked_checks": [c["id"] for c in blocked],
            }
            state["status"] = "RECOVERY_REQUIRED" if failed else "BLOCKED"
            _save_readiness(db, state)
            return {
                "status": "RECOVERY_REQUIRED" if failed else "EXTERNAL_BLOCKER",
                "failed_checks": [c["id"] for c in failed],
                "blocked_checks": [c["id"] for c in blocked],
                "autonomous_recovery": recovery,
                "parallel_actions": actions,
                "in_flight_checks": [
                    c["id"] for c in state["checks"]
                    if c["status"] == "PENDING" and c["id"] in dispatched
                ],
                "dispatch_mode": "PARALLEL_WAVE",
                "instruction": (
                    "Repair only failed owners, preserve successful checks, and continue independent parallel actions. "
                    "Retest failed/blocked checks with fresh evidence; do not reset unrelated PASS checks."
                    if failed else
                    "Continue independent actions. Recheck blocked items only after the exact external blocker is resolved."
                ),
            }

        if not actions:
            pending = [c for c in state["checks"] if c["status"] == "PENDING"]
            in_flight = [c["id"] for c in state["checks"]
                         if c["status"] == "PENDING" and c["id"] in dispatched]
            if in_flight:
                _save_readiness(db, state)
                return {
                    "status": "ACTIONS_IN_PROGRESS",
                    "dispatch_mode": "PARALLEL_WAVE",
                    "in_flight_checks": in_flight,
                    "pending_checks": [c["id"] for c in pending],
                    "instruction": "Wait for the already-dispatched checks; do not dispatch duplicates.",
                }
            if pending:
                state["status"] = "BLOCKED"
                _save_readiness(db, state)
                return {
                    "status": "DEPENDENCY_BLOCKED",
                    "pending_checks": [c["id"] for c in pending],
                    "instruction": "No pending check is dependency-ready; inspect failed or missing prerequisite evidence.",
                }
            state["status"] = "READY" if all(
                c["status"] in ("PASS", "NOT_APPLICABLE") for c in state["checks"]
            ) else "NOT_READY"
            _save_readiness(db, state)
            return {"status": "COMPLETE" if state["status"] == "READY" else "NOT_READY",
                    "readiness": state["status"], "next_action": None,
                    "dispatch_mode": "PARALLEL_WAVE"}

        state["status"] = "IN_PROGRESS"
        _save_readiness(db, state)
        return {
            "status": "ACTION_REQUIRED",
            "run_id": state["run_id"],
            "dispatch_mode": "PARALLEL_WAVE",
            "actions": actions,
            "action_count": len(actions),
            "instruction": "Execute every returned independent action concurrently, then submit each result separately with its actual evidence.",
        }


def record_runtime_check(check_id, result, evidence):
    """Persist an actual host-observed readiness result and retain every attempt."""
    result = result.upper() if isinstance(result, str) else ""
    allowed = ("PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE")
    if result not in allowed:
        raise ValueError("Readiness result must be PASS, FAIL, BLOCKED or NOT_APPLICABLE.")
    if not isinstance(evidence, dict):
        raise ValueError("Readiness evidence must be a JSON object with summary, artifacts and details.")
    if not isinstance(evidence.get("summary"), str) or not evidence["summary"].strip():
        raise ValueError("Readiness evidence field 'summary' is required and must be a non-empty string.")
    if "details" in evidence and not isinstance(evidence["details"], dict):
        raise ValueError("Readiness evidence field 'details' must be a JSON object; use {} when no extra details apply.")
    artifacts = evidence.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts or not all(isinstance(x, str) and x.strip() for x in artifacts):
        raise ValueError("Readiness evidence requires real inspectable artifacts paths or URLs.")
    with connect() as db:
        state = _active_readiness(db)
        item = next((c for c in state["checks"] if c["id"] == check_id), None)
        if item is None:
            raise ValueError("Unknown readiness check: " + str(check_id))
        if item["status"] in ("PASS", "NOT_APPLICABLE"):
            raise ValueError("Completed readiness check cannot be overwritten.")
        dispatched = set(state.setdefault("dispatched", []))
        if check_id not in dispatched and item["status"] not in ("FAIL", "BLOCKED"):
            eligible = []
            check_map = {c["id"]: c for c in state["checks"]}
            for candidate in state["checks"]:
                if candidate["status"] != "PENDING":
                    continue
                if all(check_map.get(dep, {}).get("status") in ("PASS", "NOT_APPLICABLE")
                       for dep in candidate.get("depends_on", [])):
                    eligible.append(candidate["id"])
            raise ValueError(
                "Readiness check was not dispatched in the current parallel wave. "
                "Eligible checks: " + (", ".join(eligible) if eligible else "none") +
                ". Call get_readiness_next before submitting evidence."
            )
        if result == "NOT_APPLICABLE" and check_id != "qa_testing_build":
            raise ValueError("Only the existing application-artifact check may be NOT_APPLICABLE.")
        evidence = dict(evidence)
        details = dict(evidence.get("details", {}))
        evidence["details"] = details
        if item.get("dynamic") and result == "PASS":
            execution = details.get("domain_check_execution")
            if (not isinstance(execution, dict)
                    or execution.get("owner") != item.get("owner")
                    or not isinstance(execution.get("executor"), str) or not execution["executor"].strip()
                    or not isinstance(execution.get("session_id"), str) or not execution["session_id"].strip()
                    or not isinstance(execution.get("commands"), list) or not execution["commands"]
                    or any(not isinstance(command, str) or not command.strip() for command in execution["commands"])
                    or type(execution.get("exit_code")) is not int or execution["exit_code"] != 0
                    or not isinstance(execution.get("artifacts"), list) or not execution["artifacts"]
                    or any(not isinstance(ref, str) or not ref.strip() for ref in execution["artifacts"])
                    or not isinstance(execution.get("checks"), list) or not execution["checks"]
                    or any(not isinstance(check, dict) or check.get("status") != "PASS"
                           or not isinstance(check.get("name"), str) or not check["name"].strip()
                           for check in execution["checks"])):
                raise ValueError(
                    "Dynamic domain readiness PASS requires details.domain_check_execution with matching owner, "
                    "executor, session_id, actual commands, exit_code=0, inspectable artifacts and named PASS checks."
                )
        # Accept both historical top-level and canonical details placement while
        # rejecting conflicting duplicate values.
        for field in ("evolution_manager_status", "test_suite_status",
                      "evolution_mcp_tools_verified", "brain_evolution_probe",
                      "test_suites"):
            if field in details:
                if field in evidence and evidence[field] != details[field]:
                    raise ValueError(
                        "Conflicting readiness evidence for " + field +
                        "; provide one consistent value (prefer evidence.details." + field + ")."
                    )
                evidence.setdefault(field, details[field])
            elif field in evidence and field == "test_suites":
                details[field] = evidence[field]
        if check_id in ("mcp_live_connection", "workspace_environment", "engineer_team_activation") and result == "PASS":
            host = evidence.get("host_execution")
            if (not isinstance(host, dict)
                    or not isinstance(host.get("executor"), str) or not host["executor"].strip()
                    or not isinstance(host.get("session_id"), str) or not host["session_id"].strip()
                    or not isinstance(host.get("commands"), list) or not host["commands"]
                    or any(not isinstance(command, str) or not command.strip() for command in host["commands"])
                    or not isinstance(host.get("artifacts"), list) or not host["artifacts"]
                    or any(not isinstance(path, str) or not path.strip() for path in host["artifacts"])):
                raise ValueError(
                    check_id + " PASS requires host_execution with executor, session_id, actual commands and inspectable artifacts. "
                    "MCP tool discovery alone is not host execution proof."
                )
        if check_id == "mcp_live_connection" and result == "PASS":
            handshake = details.get("mcp_handshake")
            required_handshake_fields = (
                isinstance(handshake, dict)
                and handshake.get("initialized") is True
                and handshake.get("tools_list_verified") is True
                and handshake.get("tool_invocation_verified") is True
                and isinstance(handshake.get("transport"), str) and handshake["transport"].strip()
                and isinstance(handshake.get("protocol_version"), str) and handshake["protocol_version"].strip()
                and isinstance(handshake.get("session_id"), str)
                and handshake.get("session_id") == evidence["host_execution"].get("session_id")
                and isinstance(handshake.get("evidence"), list) and bool(handshake["evidence"])
                and all(isinstance(ref, str) and ref.strip() for ref in handshake["evidence"])
            )
            if not required_handshake_fields:
                raise ValueError(
                    "MCP live connection PASS requires actual client handshake proof in "
                    "details.mcp_handshake: initialized, tools_list_verified, "
                    "tool_invocation_verified, transport, protocol_version, matching session_id and evidence."
                )
        if check_id == "brain_runtime" and result == "PASS":
            evidence = validate_brain_readiness_evidence(
                evidence, "Brain runtime",
                ["brain_imports", "api_health", "persistent_state", "readiness_state", "task_intake"]
            )
        if check_id == "internal_verification" and result == "PASS":
            evidence = validate_brain_readiness_evidence(
                evidence, "Brain internal verification",
                ["evidence_validation", "state_persistence", "assessment_gate", "recovery_routing", "readiness_dispatcher"],
                require_test_suites=True
            )
        if check_id == "system_integration" and result == "PASS":
            integration = details.get("integration_verification")
            required_edges = {
                ("MCP Server", "Intelligent Brain"),
                ("Intelligent Brain", "Intelligent Agent"),
                ("Intelligent Agent", "25 Engineers"),
                ("25 Engineers", "Intelligent Brain"),
                ("QA Automation Engineer", "Intelligent Brain"),
                ("QA Testing Engineer", "Intelligent Brain"),
                ("Intelligent Brain", "Intelligent Agent (consolidated report)"),
            }
            edges = integration.get("message_flows") if isinstance(integration, dict) else None
            observed = set()
            if (not isinstance(integration, dict)
                    or not isinstance(integration.get("session_id"), str)
                    or not integration["session_id"].strip()
                    or not isinstance(edges, list)):
                raise ValueError("System integration PASS requires details.integration_verification with a session_id and message_flows.")
            for edge in edges:
                if (not isinstance(edge, dict)
                        or not isinstance(edge.get("source"), str)
                        or not isinstance(edge.get("target"), str)
                        or edge.get("status") != "PASS"
                        or not isinstance(edge.get("evidence"), list) or not edge["evidence"]
                        or any(not isinstance(ref, str) or not ref.strip() for ref in edge["evidence"])):
                    raise ValueError("Every integration message flow requires source, target, PASS and inspectable evidence.")
                observed.add((edge["source"], edge["target"]))
            missing_edges = required_edges - observed
            if missing_edges:
                raise ValueError("System integration PASS is missing verified message flows: " +
                                 ", ".join(source + " -> " + target for source, target in sorted(missing_edges)))
        if check_id == "failure_recovery" and result == "PASS":
            drill = details.get("recovery_drill")
            required_scenarios = {"PROJECT_DEFECT", "SYSTEM_FAILURE"}
            scenarios = drill.get("scenarios") if isinstance(drill, dict) else None
            observed_scenarios = set()
            if not isinstance(scenarios, list):
                raise ValueError("Failure recovery PASS requires details.recovery_drill.scenarios.")
            for scenario in scenarios:
                if (not isinstance(scenario, dict)
                        or scenario.get("failure_injected") is not True
                        or scenario.get("detected") is not True
                        or scenario.get("recovery_result") != "PASS"
                        or scenario.get("retest_result") != "PASS"
                        or scenario.get("isolated_test_fixture") is not True
                        or not isinstance(scenario.get("owner_routed_to"), str)
                        or not scenario["owner_routed_to"].strip()
                        or not isinstance(scenario.get("evidence"), list) or not scenario["evidence"]
                        or any(not isinstance(ref, str) or not ref.strip() for ref in scenario["evidence"])):
                    raise ValueError("Each recovery scenario requires injected/detected failure, owner routing, PASS recovery/retest, isolated fixture and evidence.")
                observed_scenarios.add(scenario.get("scenario"))
            if not required_scenarios.issubset(observed_scenarios):
                raise ValueError("Failure recovery PASS requires PROJECT_DEFECT and SYSTEM_FAILURE scenarios.")
        if check_id == "qa_automation" and result == "PASS":
            suites = details.get("test_suites")
            if not isinstance(suites, list) or not suites:
                raise ValueError("QA Automation PASS requires per-suite execution results.")
            for suite in suites:
                if not isinstance(suite, dict):
                    raise ValueError("QA Automation suite result must be an object.")
                total, passed = suite.get("total"), suite.get("passed")
                failed, errors, exit_code = suite.get("failed"), suite.get("errors"), suite.get("exit_code")
                if (not isinstance(suite.get("suite"), str) or not suite["suite"].strip()
                        or type(total) is not int or total <= 0
                        or type(passed) is not int or type(failed) is not int or type(errors) is not int
                        or type(exit_code) is not int or exit_code != 0
                        or failed != 0 or errors != 0 or passed != total):
                    raise ValueError("QA Automation PASS requires every test in every suite to pass with zero failures/errors.")
        if check_id == "qa_testing_build" and result in ("PASS", "NOT_APPLICABLE"):
            discovery = details.get("application_discovery")
            if not isinstance(discovery, dict) or discovery.get("complete") is not True:
                raise ValueError("QA Testing requires complete project-context discovery evidence.")
            targets = discovery.get("targets")
            searched = discovery.get("searched_paths")
            if not isinstance(targets, list):
                raise ValueError("Application discovery must include a targets list.")
            project_root = discovery.get("project_root")
            if not isinstance(project_root, str) or not project_root.strip():
                raise ValueError("Application discovery must identify the actual project_root.")
            if discovery.get("project_root_scanned") is not True:
                raise ValueError("QA Testing discovery must confirm recursive project-root scanning.")
            if discovery.get("build_output_roots_scanned") is not True:
                raise ValueError("QA Testing discovery must confirm build-output scanning, including Builds/ when present.")
            if not isinstance(searched, list) or not searched or not all(
                    isinstance(path, str) and path.strip() for path in searched):
                raise ValueError("Application discovery must list every searched path.")
            if not isinstance(discovery.get("excluded_paths", []), list):
                raise ValueError("Application discovery excluded_paths must be a list with reasons recorded for exclusions.")
            assessment = details.get("qa_assessment")
            if not isinstance(assessment, dict) or assessment.get("decision") not in ("APPLICABLE", "NOT_APPLICABLE"):
                raise ValueError("QA Testing must independently record APPLICABLE or NOT_APPLICABLE with a reason.")
            if not isinstance(assessment.get("reason"), str) or not assessment["reason"].strip():
                raise ValueError("QA Testing assessment requires a project-specific reason.")
            if result == "NOT_APPLICABLE":
                if targets or assessment.get("decision") != "NOT_APPLICABLE":
                    raise ValueError("NOT_APPLICABLE is allowed only when no relevant runnable/testable application target exists.")
                if discovery.get("no_targets_confirmed") is not True or not isinstance(searched, list) or not searched:
                    raise ValueError("No-target result requires complete searched-path evidence and explicit confirmation.")
                if not evidence.get("discovery_basis"):
                    raise ValueError("NOT_APPLICABLE requires concrete discovery_basis evidence.")
            else:
                if assessment.get("decision") != "APPLICABLE":
                    raise ValueError("PASS requires QA Testing to identify applicable verification.")
                validate_manual_application_launch(details, "QA Testing readiness", evidence.get("commands"))
                checks = details.get("qa_checks")
                if not isinstance(checks, list) or not checks:
                    raise ValueError("QA Testing PASS requires relevant executed QA checks.")
                if any(not isinstance(x, dict) or x.get("status") != "PASS"
                       or not isinstance(x.get("name"), str) or not x["name"].strip()
                       for x in checks):
                    raise ValueError("QA Testing checks must contain named PASS results.")
                if not targets and not searched:
                    raise ValueError("No-target PASS requires searched-path evidence.")
        if check_id == "brain_autonomous_evolution" and result == "PASS":
            if evidence.get("evolution_manager_status") != "AVAILABLE" or evidence.get("test_suite_status") != "PASS" or evidence.get("evolution_mcp_tools_verified") is not True:
                raise ValueError("Autonomous Evolution PASS requires a READY manager, passing tests and verified MCP tools.")
            probe = evidence.get("brain_evolution_probe")
            if (not isinstance(probe, dict) or probe.get("status") != "PASS"
                    or not isinstance(probe.get("method"), str) or not probe["method"].strip()
                    or not isinstance(probe.get("evidence"), list) or not probe["evidence"]
                    or probe.get("persistent_changes") not in ([], None)):
                raise ValueError("Brain Autonomous Evolution requires a verified non-persistent discovery/planning probe.")
        if check_id == "engineer_profiles" and result == "PASS":
            profiles = evidence.get("engineer_profiles")
            if not isinstance(profiles, list) or len(profiles) != 25 or set(profiles) != set(ENGINEERS):
                raise ValueError("Engineer profile PASS requires the exact 25 canonical profiles.")
        if check_id == "engineer_team_activation" and result == "PASS":
            reports = evidence.get("engineer_reports")
            if not isinstance(reports, list) or len(reports) != 25:
                raise ValueError("Engineer activation PASS requires engineer_reports: a list of exactly 25 objects.")
            if any(not isinstance(x, dict) for x in reports):
                raise ValueError("Each engineer_reports item must be an object containing engineer, engineer_name and execution_id.")
            names = [canonical_engineer_name(x.get("engineer")) for x in reports]
            if len(names) != 25 or set(names) != set(ENGINEERS):
                raise ValueError("Engineer activation identity mismatch. Required canonical roster: " + ", ".join(ENGINEERS))
            if any(item.get("engineer") not in ENGINEERS for item in reports):
                raise ValueError("Engineer reports must use canonical identities; Geospatial Systems Engineer is a folder name, not a report identity.")
            if any(x.get("activation_status") != "ACTIVATED" for x in reports):
                raise ValueError("All 25 Engineers must report ACTIVATED for PASS.")
            execution_ids = []
            for report_item in reports:
                inspection = report_item.get("inspection")
                required_lists = ("inspected_paths", "existing_assets", "missing_items")
                if (not isinstance(report_item.get("engineer_name"), str)
                        or report_item["engineer_name"] != report_item.get("engineer")
                        or not isinstance(report_item.get("execution_id"), str) or not report_item["execution_id"].strip()
                        or not isinstance(inspection, dict)
                        or not isinstance(inspection.get("domain"), str) or not inspection["domain"].strip()
                        or any(not isinstance(inspection.get(key), list) for key in required_lists)
                        or not inspection["inspected_paths"]
                        or any(not isinstance(path, str) or not path.strip() for path in inspection["inspected_paths"])
                        or not isinstance(report_item.get("findings"), list) or not report_item["findings"]
                        or any(not isinstance(finding, str) or not finding.strip() for finding in report_item["findings"])
                        or any(not isinstance(report_item.get(key), list) for key in
                               ("risks", "missing_requirements", "improvement_proposals", "evidence"))
                        or any(not isinstance(value, str) or not value.strip()
                               for key in ("risks", "missing_requirements", "improvement_proposals", "evidence")
                               for value in report_item[key])
                        or not report_item["evidence"] or report_item.get("no_product_changes") is not True):
                    raise ValueError("Every Engineer activation report requires identity, domain inspection, findings, risks, missing requirements, proposals, evidence and no-product-change confirmation.")
                execution_ids.append(report_item["execution_id"])
            if len(set(execution_ids)) != 25:
                raise ValueError("Engineer activation execution_id values must be unique across all 25 reports.")
            if evidence.get("dispatch_mode") != "PARALLEL_BROADCAST":
                raise ValueError("All 25 Engineers must be dispatched through one parallel broadcast.")
            if not isinstance(evidence.get("broadcast_evidence"), list) or not evidence["broadcast_evidence"]:
                raise ValueError("Parallel Engineer activation requires observable broadcast evidence.")
            # Engineers, not Brain, discover project-specific readiness work.
            # Every Engineer must explicitly return an empty or populated proposal list.
            dynamic_checks = []
            seen_dynamic_ids = set()
            for report_item in reports:
                engineer_name = report_item["engineer"]
                engineer_slug = re.sub(r"[^a-z0-9]+", "_", engineer_name.lower()).strip("_")
                expected_prefix = "domain_" + engineer_slug + "_"
                proposals = report_item.get("domain_readiness_checks")
                if not isinstance(proposals, list):
                    raise ValueError(
                        engineer_name + " must provide domain_readiness_checks, including [] when no extra check is needed."
                    )
                if len(proposals) > 10:
                    raise ValueError(engineer_name + " may propose at most 10 additional readiness checks per run.")
                for proposal in proposals:
                    if not isinstance(proposal, dict):
                        raise ValueError("Every domain readiness proposal must be an object.")
                    proposal_id = proposal.get("id")
                    title = proposal.get("title")
                    action = proposal.get("action")
                    refs = proposal.get("evidence_refs")
                    if (not isinstance(proposal_id, str)
                            or not re.fullmatch(r"[a-z0-9][a-z0-9_-]{2,95}", proposal_id)
                            or not proposal_id.startswith(expected_prefix)
                            or not isinstance(title, str) or not title.strip()
                            or not isinstance(action, str) or not action.strip()
                            or not isinstance(refs, list) or not refs
                            or any(not isinstance(ref, str) or not ref.strip() for ref in refs)):
                        raise ValueError(
                            engineer_name + " domain readiness check requires an owner-prefixed id, title, action and evidence_refs."
                        )
                    if proposal_id in seen_dynamic_ids or any(c["id"] == proposal_id for c in state["checks"]):
                        raise ValueError("Duplicate readiness check ID: " + proposal_id)
                    seen_dynamic_ids.add(proposal_id)
                    dynamic_checks.append({
                        "id": proposal_id,
                        "title": title.strip(),
                        "owner": engineer_name,
                        "source_engineer": engineer_name,
                        "dynamic": True,
                        "evidence_refs": list(dict.fromkeys(refs)),
                        "action": action.strip(),
                        "depends_on": ["engineer_team_activation"],
                        "status": "PENDING",
                        "attempts": [],
                    })
            state["checks"].extend(dynamic_checks)
            state["history"].append({
                "event": "ENGINEER_DOMAIN_CHECKS_REGISTERED",
                "count": len(dynamic_checks),
                "check_ids": [item["id"] for item in dynamic_checks],
                "at": now(),
            })
        if check_id == "engineer_autonomous_evolution" and result == "PASS":
            reports = evidence.get("engineer_evolution_reports")
            if not isinstance(reports, list) or len(reports) != 25:
                raise ValueError("Evolution probe requires one individual report from each Engineer.")
            names = [x.get("engineer") for x in reports if isinstance(x, dict)]
            if len(names) != 25 or set(names) != set(ENGINEERS):
                raise ValueError("Evolution probe reports must contain each canonical Engineer exactly once.")
            for report_item in reports:
                probe = report_item.get("evolution_probe") if isinstance(report_item, dict) else None
                if (not isinstance(probe, dict) or probe.get("status") not in ("PASS", "NO_GAP")
                        or not isinstance(probe.get("method"), str) or not probe["method"].strip()
                        or not isinstance(probe.get("evidence"), list) or not probe["evidence"]):
                    raise ValueError("Every Engineer must prove capability discovery/validation or evidence-backed NO_GAP.")
                if probe.get("persistent_changes") not in ([], None):
                    raise ValueError("READINESS_ONLY evolution probes cannot persistently change Engineer or product files.")
        if check_id == "tool_management" and result == "PASS":
            reports = evidence.get("engineer_tool_reports")
            if not isinstance(reports, list) or len(reports) != 25:
                raise ValueError("Tool readiness requires one tool-needs report from each Engineer.")
            names = [x.get("engineer") for x in reports if isinstance(x, dict)]
            if len(names) != 25 or set(names) != set(ENGINEERS):
                raise ValueError("Tool-needs reports must contain each canonical Engineer exactly once.")
            requested_tool_ids = set()
            for report_item in reports:
                needs = report_item.get("tool_needs") if isinstance(report_item, dict) else None
                if not isinstance(needs, list):
                    raise ValueError("Every Engineer must report tool_needs, including an empty list.")
                for need in needs:
                    if (not isinstance(need, dict)
                            or not isinstance(need.get("tool_id"), str) or not need["tool_id"].strip()
                            or not isinstance(need.get("reason"), str) or not need["reason"].strip()):
                        raise ValueError("Each tool need requires a tool_id and task/domain-specific reason.")
                    requested_tool_ids.add(need["tool_id"])
            results = details.get("tool_results", [])
            if not isinstance(results, list):
                raise ValueError("Tool installation/invocation results must be a list.")
            result_tool_ids = set()
            for tool_result in results:
                if (not isinstance(tool_result, dict)
                        or not isinstance(tool_result.get("tool_id"), str) or not tool_result["tool_id"].strip()
                        or tool_result.get("status") not in ("INSTALLED_AND_VERIFIED", "ALREADY_AVAILABLE_AND_VERIFIED", "HOST_TOOL_VERIFIED")
                        or tool_result.get("invocation_verified") is not True
                        or not isinstance(tool_result.get("evidence"), list) or not tool_result["evidence"]):
                    raise ValueError("Every requested/installed tool must have actual invocation evidence.")
                result_tool_ids.add(tool_result["tool_id"])
            if requested_tool_ids != result_tool_ids:
                raise ValueError("Every reported tool need must have one matching verified invocation result; no unrequested tools may be installed.")
        if check_id == "engineer_profiles" and result == "PASS":
            cache_context = evidence.get("cache_context")
            if isinstance(cache_context, dict):
                source_revision = cache_context.get("source_revision")
                environment_fingerprint = cache_context.get("environment_fingerprint")
                if (isinstance(source_revision, str) and re.fullmatch(r"[0-9a-fA-F]{7,64}", source_revision)
                        and isinstance(environment_fingerprint, str)
                        and re.fullmatch(r"[0-9a-fA-F]{16,128}", environment_fingerprint)):
                    cache_key = source_revision.lower() + ":" + environment_fingerprint.lower() + ":" + check_id
                    db.execute(
                        "INSERT OR REPLACE INTO readiness_cache VALUES (?,?,?,?,?,?)",
                        (cache_key, check_id, source_revision.lower(),
                         environment_fingerprint.lower(), json.dumps(evidence, ensure_ascii=False), now()),
                    )
        attempts = item.get("attempts")
        if not isinstance(attempts, list):
            raise ValueError(
                "Readiness state integrity error: attempts for " + check_id +
                " are not a list. State was not modified; inspect the persisted run."
            )
        attempt = {"result": result, "evidence": evidence, "at": now()}
        attempts.append(attempt)
        dispatched.discard(check_id)
        state["dispatched"] = sorted(dispatched)
        item["status"] = result
        state["history"].append({"event": "READINESS_CHECK_" + result, "check_id": check_id, "at": now()})
        if result == "FAIL":
            state["status"] = "RECOVERY_REQUIRED"
        elif result == "BLOCKED":
            state["status"] = "BLOCKED"
        elif all(c["status"] in ("PASS", "NOT_APPLICABLE") for c in state["checks"]):
            state["status"] = "READY"
        else:
            state["status"] = "IN_PROGRESS"
        _save_readiness(db, state)
        return {"run_id": state["run_id"], "check_id": check_id,
                "check_status": result, "readiness_status": state["status"],
                "next_action": "Diagnose and repair before continuing." if result == "FAIL" else
                    ("Resolve external blocker before continuing." if result == "BLOCKED" else "Run --readiness-next.")}


def reuse_readiness_cache(check_id, source_revision, environment_fingerprint):
    """Reuse only revision- and environment-matched static Engineer profile inventory evidence."""
    if check_id != "engineer_profiles":
        raise ValueError("Only the static engineer_profiles inventory check is cache-eligible.")
    if not isinstance(source_revision, str) or not re.fullmatch(r"[0-9a-fA-F]{7,64}", source_revision):
        raise ValueError("source_revision must be a Git commit SHA (7-64 hexadecimal characters).")
    if not isinstance(environment_fingerprint, str) or not re.fullmatch(r"[0-9a-fA-F]{16,128}", environment_fingerprint):
        raise ValueError("environment_fingerprint must be a stable SHA-256-derived hexadecimal fingerprint.")
    cache_key = source_revision.lower() + ":" + environment_fingerprint.lower() + ":" + check_id
    with connect() as db:
        row = db.execute(
            "SELECT evidence_json FROM readiness_cache WHERE cache_key=? AND check_id=?",
            (cache_key, check_id),
        ).fetchone()
    if row is None:
        return {"status": "CACHE_MISS", "check_id": check_id, "cache_key": cache_key}
    evidence = json.loads(row["evidence_json"])
    evidence["cache_reuse"] = {
        "source_revision": source_revision.lower(),
        "environment_fingerprint": environment_fingerprint.lower(),
        "cache_key": cache_key,
        "reused": True,
    }
    result = record_runtime_check(check_id, "PASS", evidence)
    result["cache_status"] = "CACHE_HIT"
    result["cache_key"] = cache_key
    return result


def readiness_status():
    with connect() as db:
        state = _active_readiness(db)
        counts = {key: sum(c["status"] == key for c in state["checks"])
                  for key in ("PENDING", "PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE")}
        if counts["FAIL"]:
            status_value = "RECOVERY_REQUIRED"
        elif counts["BLOCKED"]:
            status_value = "BLOCKED"
        elif counts["PENDING"]:
            status_value = "IN_PROGRESS"
        else:
            status_value = "READY"
        state["status"] = status_value
        _save_readiness(db, state)
        return {"run_id": state["run_id"], "mode": "READINESS_ONLY",
                "status": status_value, "counts": counts,
                "dispatched": list(state.get("dispatched", [])),
                "checks": [{"id": c["id"], "title": c["title"], "owner": c["owner"],
                            "supporting_owners": c.get("supporting_owners", []),
                            "source_engineer": c.get("source_engineer"),
                            "dynamic": c.get("dynamic", False),
                            "evidence_refs": c.get("evidence_refs", []),
                            "action": c["action"], "depends_on": c.get("depends_on", []),
                            "status": c["status"], "dispatched": c["id"] in state.get("dispatched", []),
                            "attempts": c.get("attempts", []),
                            "latest_evidence": c.get("attempts", [])[-1].get("evidence", {}) if c.get("attempts") else {}}
                           for c in state["checks"]],
                "history": state["history"]}


def _tool_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{1,63}", value):
        raise ValueError("tool_id must be a lowercase slug (2-64 characters).")
    return value


def _tool_registry():
    TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    if not TOOLS_REGISTRY.exists():
        TOOLS_REGISTRY.write_text(json.dumps({
            "schema_version": 1, "managed_by": "Intelligent Brain",
            "install_root": "Intelligent Agent/Tools", "tools": []
        }, indent=2), encoding="utf-8")
    try:
        value = json.loads(TOOLS_REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError("Tools registry is unreadable: " + str(exc))
    if not isinstance(value, dict) or not isinstance(value.get("tools"), list):
        raise ValueError("Tools registry schema is invalid.")
    return value


def record_tool_usage(tool_id, used_by, task_id=""):
    """Update last-used metadata whenever a verified shared tool is actually invoked."""
    tool_id = _tool_id(tool_id)
    if not isinstance(used_by, str) or used_by not in ENGINEERS + ["IDE AI Agent", "Intelligent Brain"]:
        raise ValueError("Tool usage reporter must be a known Engineer, Brain or IDE AI Agent.")
    registry = _tool_registry()
    item = next((entry for entry in registry["tools"] if entry.get("tool_id") == tool_id), None)
    if item is None or item.get("verification") != "PASS":
        raise ValueError("Only a verified registered shared tool can have usage recorded.")
    stamp = now()
    item["last_used_at"] = stamp
    item["last_used_by"] = used_by
    item["last_used_task_id"] = task_id.strip() if isinstance(task_id, str) else ""
    item["usage_count"] = int(item.get("usage_count", 0)) + 1
    item["lifecycle_status"] = "ACTIVE"
    temp_registry = TOOLS_REGISTRY.with_suffix(".tmp")
    temp_registry.write_text(json.dumps(registry, indent=2), encoding="utf-8")
    os.replace(temp_registry, TOOLS_REGISTRY)
    return {"status": "RECORDED", "tool_id": tool_id, "last_used_at": stamp, "usage_count": item["usage_count"]}


def tool_cleanup_plan():
    """Brain-owned cleanup: remove verified shared tool folders after 30 days of inactivity."""
    registry = _tool_registry()
    stamp = datetime.now(timezone.utc)
    removed, retained = [], []
    for item in list(registry["tools"]):
        if item.get("verification") != "PASS":
            continue
        last_value = item.get("last_used_at") or item.get("installed_at")
        try:
            last_used = datetime.fromisoformat(last_value.replace("Z", "+00:00"))
            if last_used.tzinfo is None:
                last_used = last_used.replace(tzinfo=timezone.utc)
        except (AttributeError, TypeError, ValueError):
            item["lifecycle_status"] = "REVIEW_REQUIRED"
            retained.append({"tool_id": item.get("tool_id"), "reason": "Invalid usage timestamp"})
            continue
        inactive_days = (stamp - last_used.astimezone(timezone.utc)).total_seconds() / 86400
        if inactive_days < 30:
            continue
        if item.get("protected") is True or item.get("required") is True or item.get("active_tasks") or item.get("dependents") or item.get("project_references"):
            item["lifecycle_status"] = "RETAINED_IN_USE_OR_PROTECTED"
            retained.append({"tool_id": item.get("tool_id"), "reason": "Protected or referenced by active work"})
            continue
        tool_id = _tool_id(item.get("tool_id"))
        target = (TOOLS_DIR / tool_id).resolve()
        if target.parent != TOOLS_DIR.resolve() or target == TOOLS_DIR.resolve() or target.is_symlink():
            item["lifecycle_status"] = "REVIEW_REQUIRED"
            retained.append({"tool_id": tool_id, "reason": "Unsafe tool directory path"})
            continue
        if target.exists():
            if not target.is_dir():
                item["lifecycle_status"] = "REVIEW_REQUIRED"
                retained.append({"tool_id": tool_id, "reason": "Tool path is not a directory"})
                continue
            shutil.rmtree(target)
        removed.append({"tool_id": tool_id, "removed_path": "Intelligent Agent/Tools/" + tool_id, "inactive_days": round(inactive_days, 2), "folder_removed": not target.exists()})
        registry["tools"] = [entry for entry in registry["tools"] if entry.get("tool_id") != tool_id]
    temp_registry = TOOLS_REGISTRY.with_suffix(".tmp")
    temp_registry.write_text(json.dumps(registry, indent=2), encoding="utf-8")
    os.replace(temp_registry, TOOLS_REGISTRY)
    return {"status": "CLEANUP_COMPLETED", "inactive_threshold_days": 30, "removed_tools": removed, "removed_count": len(removed), "retained_tools": retained, "brain_executed_cleanup": True}


def submit_tool_cleanup_result(tool_id, result, evidence):
    """Remove registry entry only after Kilo Code proves the exact tool folder was removed."""
    tool_id = _tool_id(tool_id)
    result = result.upper() if isinstance(result, str) else ""
    if result not in ("REMOVED", "BLOCKED", "FAILED"):
        raise ValueError("Cleanup result must be REMOVED, BLOCKED or FAILED.")
    if not isinstance(evidence, dict) or not isinstance(evidence.get("summary"), str) or not evidence["summary"].strip():
        raise ValueError("Cleanup requires a non-empty evidence summary.")
    registry = _tool_registry()
    item = next((entry for entry in registry["tools"] if entry.get("tool_id") == tool_id), None)
    if item is None:
        raise ValueError("Tool is not registered.")
    if item.get("lifecycle_status") != "REMOVAL_PENDING":
        raise ValueError("Tool has no pending Brain-authorized cleanup request.")
    if result == "REMOVED":
        if evidence.get("removed_path") != "Intelligent Agent/Tools/" + tool_id or evidence.get("target_absent") is not True:
            raise ValueError("Removal requires evidence that the exact shared tool directory is absent.")
        registry["tools"] = [entry for entry in registry["tools"] if entry.get("tool_id") != tool_id]
    else:
        item["lifecycle_status"] = "RETAINED_REVIEW_REQUIRED"
        item["cleanup_result"] = result
        item["cleanup_evidence"] = evidence
    temp_registry = TOOLS_REGISTRY.with_suffix(".tmp")
    temp_registry.write_text(json.dumps(registry, indent=2), encoding="utf-8")
    os.replace(temp_registry, TOOLS_REGISTRY)
    return {"status": result, "tool_id": tool_id, "registry_updated": True}

def request_tool(tool_id, package, version, requested_by, reason):
    """Validate and persist a tool request; never install packages inside Brain."""
    tool_id = _tool_id(tool_id)
    if not isinstance(package, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", package):
        raise ValueError("Only a valid PyPI package name is supported.")
    if not isinstance(version, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.!+_-]{0,63}", version):
        raise ValueError("A pinned package version is required.")
    if not isinstance(requested_by, str) or requested_by not in ENGINEERS + ["IDE AI Agent"]:
        raise ValueError("Requester must be one of the 25 Engineers or IDE AI Agent.")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("A task-specific tool requirement reason is required.")
    registry = _tool_registry()
    existing_package = next((
        item for item in registry["tools"]
        if str(item.get("package", "")).casefold() == package.casefold()
        and item.get("version") == version
        and item.get("verification") == "PASS"
    ), None)
    if existing_package:
        return {"status": "AVAILABLE", "already_installed": True, "tool": existing_package,
                "message": "A verified matching package already exists in the shared Tools library."}
    if any(item.get("tool_id") == tool_id for item in registry["tools"]):
        raise ValueError("tool_id is already registered for a different package/version.")
    with connect() as db:
        rows = db.execute("SELECT request_id, state_json FROM tool_requests").fetchall()
        pending = next((
            (row["request_id"], json.loads(row["state_json"])) for row in rows
            if json.loads(row["state_json"]).get("package", "").casefold() == package.casefold()
            and json.loads(row["state_json"]).get("version") == version
            and json.loads(row["state_json"]).get("status") in ("REQUESTED", "AWAITING_HOST_INSTALL", "INSTALL_FAILED")
        ), None)
    if pending:
        return install_tool(pending[0])
    request_id = uuid.uuid4().hex
    state = {
        "request_id": request_id, "tool_id": tool_id, "package": package,
        "version": version, "requested_by": requested_by, "reason": reason.strip(),
        "status": "REQUESTED", "created_at": now(), "attempts": []
    }
    with connect() as db:
        db.execute("INSERT INTO tool_requests VALUES (?,?,?)",
                   (request_id, "REQUESTED", json.dumps(state, ensure_ascii=False)))
    return install_tool(request_id)


def install_tool(request_id):
    """Return a host-installation contract for Kilo Code; do not execute it."""
    if not isinstance(request_id, str) or not re.fullmatch(r"[0-9a-f]{32}", request_id):
        raise ValueError("Invalid tool request ID.")
    with connect() as db:
        row = db.execute("SELECT state_json FROM tool_requests WHERE request_id=?", (request_id,)).fetchone()
        if row is None:
            raise ValueError("Unknown tool request.")
        state = json.loads(row["state_json"])
        if state["status"] == "INSTALLED":
            return {"status": "INSTALLED", "request_id": request_id,
                    "tool_id": state["tool_id"], "already_installed": True}
        if state["status"] not in ("REQUESTED", "INSTALL_FAILED", "AWAITING_HOST_INSTALL"):
            raise ValueError("Tool request is not eligible for host installation.")
        registry = _tool_registry()
        if any(item.get("tool_id") == state["tool_id"] for item in registry["tools"]):
            raise ValueError("Tool ID already exists in the shared registry.")
        destination = (TOOLS_DIR / state["tool_id"]).resolve()
        root = TOOLS_DIR.resolve()
        if destination.parent != root:
            raise ValueError("Tool destination escaped the shared Tools directory.")
        if destination.exists():
            raise ValueError("Destination already exists; refusing to overwrite existing tool files.")
        command = [
            sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
            "--no-input", "--only-binary=:all:", "--no-compile",
            "--target", str(destination), state["package"] + "==" + state["version"]
        ]
        state["status"] = "AWAITING_HOST_INSTALL"
        state["execution_contract"] = {
            "executor": "Connected IDE AI Agent (Kilo Code)",
            "install_type": "pinned-python-wheel",
            "command": command,
            "target_directory": str(destination),
            "target_relative_path": "Intelligent Agent/Tools/" + state["tool_id"],
            "verification_environment": {
                "python_executable": sys.executable,
                "python_path": str(destination)
            },
            "manifest_fields": [
                "tool_id", "package", "version", "installer", "installed_at",
                "path", "verification", "evidence_artifacts"
            ],
            "required_verification": [
                "Confirm command exit_code=0",
                "Confirm installed package version matches the pinned version",
                "Run a real import or package invocation and capture its result",
                "Keep all installed package files inside the target_directory",
                "Create intelligent-tool.json in the tool folder with package/version and evidence reference"
            ],
            "report_back_with": "submit_tool_install_result"
        }
        state["attempts"].append({"at": now(), "status": "AWAITING_HOST_INSTALL"})
        db.execute("UPDATE tool_requests SET status=?, state_json=? WHERE request_id=?",
                   (state["status"], json.dumps(state, ensure_ascii=False), request_id))
        return {"status": state["status"], "request_id": request_id,
                "tool_id": state["tool_id"], "execution_contract": state["execution_contract"],
                "brain_executed_installation": False}


def submit_tool_install_result(request_id, result, evidence):
    """Record Kilo Code's observed install and invocation evidence, then register the tool."""
    if not isinstance(request_id, str) or not re.fullmatch(r"[0-9a-f]{32}", request_id):
        raise ValueError("Invalid tool request ID.")
    result = result.upper() if isinstance(result, str) else ""
    if result not in ("INSTALLED", "INSTALL_FAILED", "BLOCKED"):
        raise ValueError("Tool installation result must be INSTALLED, INSTALL_FAILED or BLOCKED.")
    if not isinstance(evidence, dict) or not isinstance(evidence.get("summary"), str) or not evidence["summary"].strip():
        raise ValueError("Host installation evidence requires a non-empty summary.")
    commands = evidence.get("commands")
    artifacts = evidence.get("artifacts")
    exit_code = evidence.get("exit_code")
    if not isinstance(commands, list) or not commands or not all(isinstance(x, str) and x.strip() for x in commands):
        raise ValueError("Host installation evidence requires actual executed commands.")
    if not isinstance(artifacts, list) or not artifacts or not all(isinstance(x, str) and x.strip() for x in artifacts):
        raise ValueError("Host installation evidence requires inspectable artifact paths or URLs.")
    if type(exit_code) is not int:
        raise ValueError("Host installation evidence requires an integer exit_code.")
    details = evidence.get("details", {})
    if not isinstance(details, dict):
        raise ValueError("Host installation evidence details must be an object.")
    with connect() as db:
        row = db.execute("SELECT state_json FROM tool_requests WHERE request_id=?", (request_id,)).fetchone()
        if row is None:
            raise ValueError("Unknown tool request.")
        state = json.loads(row["state_json"])
        if state["status"] == "INSTALLED":
            raise ValueError("Installed tool request cannot be overwritten.")
        if state["status"] not in ("AWAITING_HOST_INSTALL", "INSTALL_FAILED", "REQUESTED"):
            raise ValueError("Tool request is not awaiting host execution.")
        attempt = {"at": now(), "result": result, "evidence": evidence}
        state["attempts"].append(attempt)
        if result != "INSTALLED":
            if exit_code == 0 and result == "INSTALL_FAILED":
                raise ValueError("INSTALL_FAILED cannot report exit_code=0.")
            state["status"] = result
            state["last_error"] = evidence["summary"]
            db.execute("UPDATE tool_requests SET status=?, state_json=? WHERE request_id=?",
                       (state["status"], json.dumps(state, ensure_ascii=False), request_id))
            return {"status": state["status"], "request_id": request_id, "evidence_recorded": True}
        if exit_code != 0:
            raise ValueError("INSTALLED requires installation command exit_code=0.")
        expected_path = "Intelligent Agent/Tools/" + state["tool_id"]
        expected_absolute_path = str((TOOLS_DIR / state["tool_id"]).resolve())
        expected_package_spec = state["package"] + "==" + state["version"]
        if not any(expected_package_spec in command and expected_absolute_path in command for command in commands):
            raise ValueError("Executed command evidence must show the exact pinned package installed into its shared Tools/<tool-id> directory.")
        manifest_artifact = expected_path + "/intelligent-tool.json"
        if manifest_artifact not in artifacts:
            raise ValueError("Installation evidence must include the tool folder intelligent-tool.json manifest.")
        if details.get("installed_path") != expected_path:
            raise ValueError("Installed tool must be located inside its exact shared Tools/<tool-id> folder.")
        if details.get("package_version") != state["version"]:
            raise ValueError("Installed package version does not match the pinned requested version.")
        invocation = details.get("invocation")
        if not isinstance(invocation, dict) or invocation.get("status") != "PASS":
            raise ValueError("INSTALLED requires a successful real package import or invocation.")
        if not isinstance(invocation.get("command"), str) or not invocation["command"].strip():
            raise ValueError("Invocation evidence requires the actual command.")
        if not isinstance(invocation.get("result"), str) or not invocation["result"].strip():
            raise ValueError("Invocation evidence requires an observed result.")
        if invocation["command"] not in commands:
            raise ValueError("Actual package invocation must appear in the executed command evidence.")
        manifest = {
            "tool_id": state["tool_id"], "package": state["package"],
            "version": state["version"], "installer": "Connected IDE AI Agent",
            "install_type": "python-package", "installed_at": now(),
            "last_used_at": now(), "usage_count": 0, "lifecycle_status": "ACTIVE",
            "path": expected_path, "verification": "PASS",
            "evidence_artifacts": artifacts, "invocation": invocation
        }
        registry = _tool_registry()
        if any(item.get("tool_id") == state["tool_id"] for item in registry["tools"]):
            raise ValueError("Tool ID already exists in the shared registry.")
        registry["tools"].append(manifest)
        temp_registry = TOOLS_REGISTRY.with_suffix(".tmp")
        temp_registry.write_text(json.dumps(registry, indent=2), encoding="utf-8")
        os.replace(temp_registry, TOOLS_REGISTRY)
        state["status"] = "INSTALLED"
        state["installed_tool"] = manifest
        db.execute("UPDATE tool_requests SET status=?, state_json=? WHERE request_id=?",
                   ("INSTALLED", json.dumps(state, ensure_ascii=False), request_id))
        return {"status": "INSTALLED", "request_id": request_id, "tool": manifest,
                "evidence_recorded": True, "brain_executed_installation": False}
def tool_request_status(request_id):
    with connect() as db:
        row = db.execute("SELECT state_json FROM tool_requests WHERE request_id=?", (request_id,)).fetchone()
        if row is None:
            raise ValueError("Unknown tool request.")
        return json.loads(row["state_json"])


def tool_registry():
    return _tool_registry()



def _evolution_manager():
    """Load the Brain-owned evolution lifecycle from its protected subsystem path."""
    path = BRAIN_DIR / "Capabilities" / "Evolution_Manager.py"
    if not path.is_file():
        raise RuntimeError("Autonomous Evolution Manager is missing.")
    spec = importlib.util.spec_from_file_location("intelligent_brain_evolution_manager", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Autonomous Evolution Manager cannot be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if getattr(module, "CAPABILITY", None) != "Evolution_Manager" or getattr(module, "DOMAIN", None) != "Intelligent Brain":
        raise RuntimeError("Evolution Manager identity validation failed.")
    return module


def evolution_status():
    return _evolution_manager().capability_status()


def evolution_discover(signals):
    path = BRAIN_DIR / "Capabilities" / "Capability_Discovery.py"
    spec = importlib.util.spec_from_file_location("intelligent_brain_capability_discovery", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Capability Discovery cannot be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.discover(signals)


def evolution_propose(data):
    if not isinstance(data, dict):
        raise ValueError("Evolution proposal must be an object.")
    return _evolution_manager().propose_capability(
        data.get("name", ""), data.get("rationale", ""), data.get("expected_behavior", ""),
        data.get("owner", ""), data.get("planned_files", []), data.get("acceptance_checks", []),
        data.get("evidence_refs", []), data.get("risk_level", "LOW")
    )


def evolution_assessments(request_id, assessments):
    return _evolution_manager().record_assessments(request_id, assessments)


def evolution_approve_high_risk(request_id, approval_ref):
    return _evolution_manager().approve_high_risk(request_id, approval_ref)


def evolution_implementation_started(request_id, execution_ref):
    return _evolution_manager().mark_implementation_started(request_id, execution_ref)


def evolution_validation(request_id, evidence):
    return _evolution_manager().record_validation(request_id, evidence)


def evolution_qa(request_id, engineer, result, evidence):
    return _evolution_manager().record_qa(request_id, engineer, result, evidence)


def evolution_integrate(request_id, manifest):
    return _evolution_manager().integrate(request_id, manifest)


def evolution_rollback(request_id, evidence):
    return _evolution_manager().rollback(request_id, evidence)


def evolution_invoke(name, arguments=None):
    path = BRAIN_DIR / "Capabilities" / "Capability_Runtime.py"
    spec = importlib.util.spec_from_file_location("intelligent_brain_capability_runtime", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Capability Runtime cannot be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.invoke(name, arguments)


def evolution_request_status(request_id):
    return _evolution_manager().get_request(request_id)



def main():
    p = argparse.ArgumentParser(description="Intelligent Brain workflow controller")
    sub = p.add_subparsers(dest="cmd", required=False)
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
    p.add_argument("--evolution-status", action="store_true")
    p.add_argument("--readiness-plan", action="store_true")
    p.add_argument("--readiness-next", action="store_true")
    p.add_argument("--readiness-status", action="store_true")
    p.add_argument("--record-runtime-check", action="store_true")
    p.add_argument("--check-id", default="")
    p.add_argument("--result", default="")
    p.add_argument("--evidence", default="{}")
    a = p.parse_args()
    try:
        if a.evolution_status:
            out = evolution_status()
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return
        if a.readiness_plan or a.readiness_next or a.readiness_status or a.record_runtime_check:
            if a.readiness_plan:
                out = readiness_plan()
            elif a.readiness_next:
                out = readiness_next()
            elif a.readiness_status:
                out = readiness_status()
            else:
                out = record_runtime_check(a.check_id, a.result, json.loads(a.evidence))
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return
        if not a.cmd:
            p.error("Choose a workflow command or a readiness flag.")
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
