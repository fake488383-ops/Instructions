"""Executable coordination core for the Intelligent System (Python 3.10+).

The core plans and records work. The connected AI Agent remains responsible for
project edits, shell commands, builds, application launches and code fixes.
"""
from __future__ import annotations
import json, os, re, uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get("INTELLIGENT_SYSTEM_DATA", ROOT / "data")).resolve()
TASKS_DIR = DATA_DIR / "tasks"
VALID_STATUSES = {"PASS", "FAIL", "NOT VERIFIED"}
SEVERITIES = {"Critical", "High", "Medium", "Low"}

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()

def _safe_id(value: str) -> str:
    if not re.fullmatch(r"[a-f0-9-]{8,64}", value):
        raise ValueError("Invalid task ID")
    return value

def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)

def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))

def health() -> dict[str, Any]:
    checks = {
        "python": {"status": "PASS", "version": os.sys.version.split()[0]},
        "data_directory": {"status": "PASS", "path": str(DATA_DIR)},
        "task_store_writable": {"status": "NOT VERIFIED", "detail": "Write probe not run"},
    }
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        probe = DATA_DIR / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        checks["task_store_writable"] = {"status": "PASS"}
    except OSError as exc:
        checks["task_store_writable"] = {"status": "FAIL", "detail": str(exc)}
    return {"status": "PASS" if all(x["status"] == "PASS" for x in checks.values()) else "FAIL",
            "checked_at": utc_now(), "checks": checks}

def create_task(title: str, request: str, acceptance_criteria: list[str] | None = None,
                project_path: str | None = None) -> dict[str, Any]:
    title, request = title.strip(), request.strip()
    if not title or not request:
        raise ValueError("title and request are required")
    task_id = str(uuid.uuid4())
    criteria = [str(x).strip() for x in (acceptance_criteria or []) if str(x).strip()]
    if not criteria:
        criteria = ["AI Agent confirms the requested change is implemented",
                    "Applicable automated checks have evidence-backed results",
                    "Manual UI verification is completed when the task changes user-visible behavior"]
    task = {
        "task_id": task_id, "title": title, "request": request,
        "project_path": project_path, "created_at": utc_now(), "updated_at": utc_now(),
        "state": "PLANNED", "acceptance_criteria": criteria,
        "plan": [
            {"owner": "AI Agent", "action": "Inspect project and implement requested change"},
            {"owner": "QA Automation Engineer", "action": "Run relevant automated tests and regression checks"},
            {"owner": "QA Engineer", "action": "Manually verify real application/UI when applicable"},
            {"owner": "Intelligent System", "action": "Evaluate evidence, return failures and track retests"},
            {"owner": "AI Agent", "action": "Fix reported defects and request retesting"}
        ],
        "checks": [], "findings": [], "feedback": [], "completion": "NOT VERIFIED"
    }
    _write_json(TASKS_DIR / f"{task_id}.json", task)
    return task

def get_task(task_id: str) -> dict[str, Any]:
    path = TASKS_DIR / f"{_safe_id(task_id)}.json"
    if not path.is_file():
        raise FileNotFoundError("Task not found")
    return _read_json(path)

def list_tasks(limit: int = 20) -> list[dict[str, Any]]:
    if not 1 <= limit <= 100:
        raise ValueError("limit must be between 1 and 100")
    if not TASKS_DIR.exists():
        return []
    paths = sorted(TASKS_DIR.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    return [{"task_id": x["task_id"], "title": x["title"], "state": x["state"],
             "completion": x["completion"], "updated_at": x["updated_at"]}
            for x in (_read_json(p) for p in paths[:limit])]

def record_result(task_id: str, engineer: str, test_name: str, status: str,
                  summary: str, evidence: list[str] | None = None,
                  severity: str = "Medium", expected: str = "", actual: str = "",
                  command: str = "", metrics: dict[str, Any] | None = None) -> dict[str, Any]:
    if status not in VALID_STATUSES:
        raise ValueError("status must be PASS, FAIL or NOT VERIFIED")
    if engineer not in {"QA Engineer", "QA Automation Engineer", "AI Agent"}:
        raise ValueError("Unknown result owner")
    if severity not in SEVERITIES:
        raise ValueError("Invalid severity")
    if not test_name.strip() or not summary.strip():
        raise ValueError("test_name and summary are required")
    task = get_task(task_id)
    result = {
        "result_id": str(uuid.uuid4()), "engineer": engineer, "test_name": test_name,
        "status": status, "summary": summary, "severity": severity,
        "expected": expected, "actual": actual, "command": command,
        "evidence": [str(x) for x in (evidence or [])],
        "metrics": metrics or {}, "recorded_at": utc_now()
    }
    task["checks"].append(result)
    if status == "FAIL":
        task["findings"].append(result)
        task["state"] = "NEEDS_FIX"
        task["feedback"].append({
            "created_at": utc_now(), "to": "AI Agent",
            "test_name": test_name, "resolved_at": None,
            "message": f"{engineer}: {test_name} failed. {summary}",
            "expected": expected, "actual": actual, "evidence": result["evidence"],
            "severity": severity, "action": "Investigate, fix, then rerun affected checks."
        })
    else:
        if status == "PASS":
            for item in task["feedback"]:
                if item.get("test_name") == test_name and item.get("resolved_at") is None:
                    item["resolved_at"] = utc_now()
        if task["state"] == "PLANNED":
            task["state"] = "TESTING"
    task["updated_at"] = utc_now()
    _refresh_completion(task)
    _write_json(TASKS_DIR / f"{task_id}.json", task)
    return result

def _refresh_completion(task: dict[str, Any]) -> None:
    # Keep the full audit trail, but use the latest result per named check to
    # determine whether a previously failing check has passed its retest.
    latest: dict[str, dict[str, Any]] = {}
    for item in task["checks"]:
        latest[item["test_name"]] = item
    statuses = [x["status"] for x in latest.values()]
    if "FAIL" in statuses:
        task["completion"] = "FAIL"
        task["state"] = "NEEDS_FIX"
    elif statuses and all(x == "PASS" for x in statuses):
        task["completion"] = "PASS"
        task["state"] = "VERIFIED"
    else:
        task["completion"] = "NOT VERIFIED"
        if task["state"] == "VERIFIED":
            task["state"] = "TESTING"

def get_feedback(task_id: str) -> list[dict[str, Any]]:
    return [x for x in get_task(task_id)["feedback"] if x.get("resolved_at") is None]

def evaluate_task(task_id: str) -> dict[str, Any]:
    task = get_task(task_id)
    _refresh_completion(task)
    return {
        "task_id": task_id, "state": task["state"], "completion": task["completion"],
        "acceptance_criteria": task["acceptance_criteria"],
        "recorded_checks": len(task["checks"]),
        "passed_records": sum(1 for x in task["checks"] if x["status"] == "PASS"),
        "failed_records": sum(1 for x in task["checks"] if x["status"] == "FAIL"),
        "warning": "PASS means all recorded checks passed; it does not prove every acceptance criterion was tested. Review coverage before declaring task complete."
    }
