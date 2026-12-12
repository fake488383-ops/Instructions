from __future__ import annotations

import json
import os
import platform
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

ROOT = Path(os.environ.get("AGENTIX_FRAMEWORK_ROOT", Path(__file__).resolve().parents[2])).resolve()
TEAM_DIR = ROOT / "Engineer Team"
CONFIG_DIR = Path(__file__).resolve().parent
CONFIG_PATH = CONFIG_DIR / "intelligent_system.config.json"
STATE_PATH = Path(os.environ.get("INTELLIGENT_SYSTEM_STATE", CONFIG_DIR / ".intelligent_system_state.json"))
VERSION = "1.0.0"

mcp = FastMCP("Intelligent System")

def now() -> str:
    return datetime.now(timezone.utc).isoformat()

def load_json(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default
    except (json.JSONDecodeError, OSError):
        return default

def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)

def state() -> dict[str, Any]:
    return load_json(STATE_PATH, {"version": VERSION, "active_task": None, "tasks": [], "events": []})

def write_state(data: dict[str, Any]) -> None:
    save_json(STATE_PATH, data)

def engineer_dirs() -> list[Path]:
    if not TEAM_DIR.is_dir():
        return []
    return sorted(p for p in TEAM_DIR.iterdir() if p.is_dir())

def safe_engineer_path(name: str) -> Path:
    candidate = (TEAM_DIR / name).resolve()
    if candidate.parent != TEAM_DIR.resolve() or not candidate.is_dir():
        raise ValueError("Unknown Engineer folder.")
    return candidate

def add_event(data: dict[str, Any], event_type: str, details: dict[str, Any]) -> None:
    data.setdefault("events", []).append({"timestamp": now(), "type": event_type, "details": details})
    data["events"] = data["events"][-500:]

@mcp.tool()
def system_status() -> dict[str, Any]:
    """Return MCP server health, project paths, task state, and detected Engineer folders."""
    current = state()
    return {
        "status": "READY" if TEAM_DIR.is_dir() and CONFIG_PATH.is_file() else "DEGRADED",
        "server": "Intelligent System",
        "version": VERSION,
        "transport": "stdio (host-configured)",
        "project_root": str(ROOT),
        "engineer_team_directory_exists": TEAM_DIR.is_dir(),
        "engineer_folder_count": len(engineer_dirs()),
        "active_task": current.get("active_task"),
        "timestamp": now(),
    }

@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Describe the available workflow tools and the connected host's responsibility."""
    return {
        "mcp_server": "Intelligent System",
        "agent_neutral": True,
        "supported_hosts": "Any MCP-compatible AI agent that supports local stdio servers",
        "workflow_tools": [
            "system_status", "get_system_capabilities", "run_self_check",
            "list_engineers", "get_engineer_instructions", "start_task",
            "record_execution", "record_automation_qa", "record_manual_qa",
            "get_workflow_status", "generate_final_report"
        ],
        "execution_boundary": "The connected AI Agent performs project edits and terminal/UI actions using its own granted host capabilities. This server coordinates workflow and stores evidence; it does not pretend to execute host actions.",
        "qa_roles": ["QA Automation Engineer", "QA Testing Engineer"],
    }

@mcp.tool()
def run_self_check() -> dict[str, Any]:
    """Run bounded server-side readiness checks; this is not a full host or application readiness gate."""
    checks = {
        "python_version": platform.python_version(),
        "team_directory_exists": TEAM_DIR.is_dir(),
        "configuration_exists": CONFIG_PATH.is_file(),
        "state_directory_writable": os.access(STATE_PATH.parent, os.W_OK) if STATE_PATH.parent.exists() else os.access(STATE_PATH.parent.parent, os.W_OK),
        "engineer_folder_count": len(engineer_dirs()),
        "qa_automation_instructions": (TEAM_DIR / "QA Automation Engineer" / "INSTRUCTIONS.md").is_file(),
        "qa_testing_instructions": (TEAM_DIR / "QA Testing Engineer" / "INSTRUCTIONS.md").is_file(),
    }
    passed = checks["team_directory_exists"] and checks["configuration_exists"] and checks["qa_automation_instructions"] and checks["qa_testing_instructions"]
    return {"status": "PASS" if passed else "FAIL", "checks": checks, "scope_note": "Host-side MCP handshake, terminal permissions, tool installation, project build, and UI testing must be verified by the connected AI Agent."}

@mcp.tool()
def list_engineers() -> list[dict[str, Any]]:
    """List Engineer domain folders and whether each has an instruction file."""
    result = []
    for folder in engineer_dirs():
        instruction = folder / "INSTRUCTIONS.md"
        result.append({"name": folder.name, "instruction_file": str(instruction.relative_to(ROOT)) if instruction.is_file() else None, "instructions_available": instruction.is_file()})
    return result

@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> dict[str, str]:
    """Read the INSTRUCTIONS.md file for one Engineer folder."""
    folder = safe_engineer_path(engineer_name)
    path = folder / "INSTRUCTIONS.md"
    if not path.is_file():
        raise ValueError("This Engineer has no INSTRUCTIONS.md file.")
    return {"engineer": engineer_name, "path": str(path.relative_to(ROOT)), "content": path.read_text(encoding="utf-8")}

@mcp.tool()
def start_task(user_request: str, constraints: str = "") -> dict[str, Any]:
    """Register a user task and return the coordination context for the connected AI Agent."""
    if not user_request.strip():
        raise ValueError("user_request must not be empty.")
    data = state()
    task_id = "IS-" + uuid.uuid4().hex[:12].upper()
    task = {
        "task_id": task_id, "request": user_request.strip(), "constraints": constraints.strip(),
        "status": "IN_PROGRESS", "phase": "PLANNING", "created_at": now(),
        "execution": [], "qa_automation": [], "qa_manual": [], "final_status": "PENDING"
    }
    data.setdefault("tasks", []).append(task)
    data["active_task"] = task_id
    add_event(data, "TASK_STARTED", {"task_id": task_id})
    write_state(data)
    return {
        "task_id": task_id,
        "phase": "PLANNING",
        "instruction": "Inspect AGENTS.md and relevant Engineer instructions. Plan the requested outcome, execute through your host capabilities, then coordinate QA Automation Engineer followed by QA Testing Engineer. Record only real evidence.",
        "registered_engineers": [p.name for p in engineer_dirs()],
        "qa_sequence": ["QA Automation Engineer", "QA Testing Engineer"],
    }

def active_task(data: dict[str, Any], task_id: str | None) -> dict[str, Any]:
    target = task_id or data.get("active_task")
    for task in reversed(data.get("tasks", [])):
        if task.get("task_id") == target:
            return task
    raise ValueError("Task not found. Start a task first or provide a valid task_id.")

@mcp.tool()
def record_execution(summary: str, status: str, evidence: str = "", task_id: str = "") -> dict[str, Any]:
    """Record actual AI Agent execution evidence; status must be PASS, FAIL, or BLOCKED."""
    status = status.upper()
    if status not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("status must be PASS, FAIL, or BLOCKED.")
    data = state()
    task = active_task(data, task_id or None)
    item = {"timestamp": now(), "summary": summary, "status": status, "evidence": evidence}
    task.setdefault("execution", []).append(item)
    task["phase"] = "EXECUTION"
    add_event(data, "EXECUTION_RECORDED", {"task_id": task["task_id"], "status": status})
    write_state(data)
    return {"task_id": task["task_id"], "recorded": True, "execution": item}

@mcp.tool()
def record_automation_qa(summary: str, status: str, evidence: str = "", task_id: str = "") -> dict[str, Any]:
    """Record QA Automation Engineer results after tests actually run."""
    status = status.upper()
    if status not in {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}:
        raise ValueError("status must be PASS, FAIL, BLOCKED, or NOT_RUN.")
    data = state()
    task = active_task(data, task_id or None)
    item = {"timestamp": now(), "engineer": "QA Automation Engineer", "summary": summary, "status": status, "evidence": evidence}
    task.setdefault("qa_automation", []).append(item)
    task["phase"] = "QA_AUTOMATION"
    add_event(data, "QA_AUTOMATION_RECORDED", {"task_id": task["task_id"], "status": status})
    write_state(data)
    return {"task_id": task["task_id"], "recorded": True, "result": item}

@mcp.tool()
def record_manual_qa(summary: str, status: str, evidence: str = "", task_id: str = "") -> dict[str, Any]:
    """Record QA Testing Engineer hands-on application verification results."""
    status = status.upper()
    if status not in {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}:
        raise ValueError("status must be PASS, FAIL, BLOCKED, or NOT_RUN.")
    data = state()
    task = active_task(data, task_id or None)
    item = {"timestamp": now(), "engineer": "QA Testing Engineer", "summary": summary, "status": status, "evidence": evidence}
    task.setdefault("qa_manual", []).append(item)
    task["phase"] = "QA_TESTING"
    add_event(data, "QA_MANUAL_RECORDED", {"task_id": task["task_id"], "status": status})
    write_state(data)
    return {"task_id": task["task_id"], "recorded": True, "result": item}

@mcp.tool()
def get_workflow_status(task_id: str = "") -> dict[str, Any]:
    """Return the current task state and recorded execution/QA evidence."""
    data = state()
    task = active_task(data, task_id or None)
    return task

@mcp.tool()
def generate_final_report(task_id: str = "") -> dict[str, Any]:
    """Generate an evidence-based report; PASS requires execution and both QA stages to pass."""
    data = state()
    task = active_task(data, task_id or None)
    execution = task.get("execution", [])
    automation = task.get("qa_automation", [])
    manual = task.get("qa_manual", [])
    all_pass = bool(execution and automation and manual) and all(x["status"] == "PASS" for x in execution + automation + manual)
    statuses = [x["status"] for x in execution + automation + manual]
    final_status = "PASS" if all_pass else ("FAIL" if "FAIL" in statuses else "BLOCKED")
    task["final_status"] = final_status
    task["status"] = "COMPLETED" if final_status == "PASS" else "NEEDS_ATTENTION"
    task["phase"] = "FINAL_REPORT"
    task["completed_at"] = now()
    add_event(data, "FINAL_REPORT_GENERATED", {"task_id": task["task_id"], "final_status": final_status})
    write_state(data)
    return {
        "task_id": task["task_id"], "final_status": final_status,
        "request": task["request"], "execution": execution,
        "qa_automation": automation, "qa_testing": manual,
        "rule": "PASS is possible only when at least one execution record and both QA stages have evidence-backed PASS results."
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")
