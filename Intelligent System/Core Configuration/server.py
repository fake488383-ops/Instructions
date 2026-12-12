from __future__ import annotations

import json
import os
import platform
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

ROOT = Path(os.environ.get("AGENTIX_FRAMEWORK_ROOT", Path(__file__).resolve().parents[2])).resolve()
TEAM_DIR = ROOT / "Intelligent System" / "Engineer Team"
CONFIG_DIR = Path(__file__).resolve().parent
CONFIG_PATH = CONFIG_DIR / "intelligent_system.config.json"
STATE_PATH = Path(os.environ.get("INTELLIGENT_SYSTEM_STATE", CONFIG_DIR / ".intelligent_system_state.json"))
VERSION = "1.2.0"
WORKFLOW_FILE = TEAM_DIR / "ENGINEERING WORKFLOW.md"
TOOL_MANAGEMENT_DIR = CONFIG_DIR / "Autonomous Tool Management"
TOOL_MANAGER = TOOL_MANAGEMENT_DIR / "tool_manager.py"
TOOL_POLICY = TOOL_MANAGEMENT_DIR / "TOOL & PERMISSION POLICY.md"
QA_ENGINEERS = {"QA Automation Engineer", "QA Testing Engineer"}
mcp = FastMCP("Intelligent System")

def now() -> str:
    return datetime.now(timezone.utc).isoformat()

def load_json(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError):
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
    return sorted(p for p in TEAM_DIR.iterdir() if p.is_dir()) if TEAM_DIR.is_dir() else []

def safe_engineer_path(name: str) -> Path:
    candidate = (TEAM_DIR / name).resolve()
    if candidate.parent != TEAM_DIR.resolve() or not candidate.is_dir():
        raise ValueError("Unknown Engineer folder.")
    return candidate

def add_event(data: dict[str, Any], event_type: str, details: dict[str, Any]) -> None:
    data.setdefault("events", []).append({"timestamp": now(), "type": event_type, "details": details})
    data["events"] = data["events"][-1000:]

def get_task(data: dict[str, Any], task_id: str = "") -> dict[str, Any]:
    target = task_id or data.get("active_task")
    for task in reversed(data.get("tasks", [])):
        if task.get("task_id") == target:
            return task
    raise ValueError("Task not found. Start a task first or provide a valid task_id.")

@mcp.tool()
def system_status() -> dict[str, Any]:
    current = state()
    return {
        "status": "READY" if TEAM_DIR.is_dir() and CONFIG_PATH.is_file() and WORKFLOW_FILE.is_file() and TOOL_MANAGER.is_file() and TOOL_POLICY.is_file() else "DEGRADED",
        "server": "Intelligent System", "version": VERSION, "transport": "stdio (host-configured)",
        "project_root": str(ROOT), "engineer_team_directory_exists": TEAM_DIR.is_dir(),
        "engineer_folder_count": len(engineer_dirs()), "workflow_policy_exists": WORKFLOW_FILE.is_file(), "tool_management_enabled": TOOL_MANAGER.is_file() and TOOL_POLICY.is_file(),
        "active_task": current.get("active_task"), "timestamp": now()
    }

@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    return {
        "mcp_server": "Intelligent System", "agent_neutral": True,
        "supported_hosts": "Any MCP-compatible AI agent supporting local stdio servers",
        "workflow_tools": ["system_status", "get_system_capabilities", "run_self_check", "list_engineers",
            "get_engineer_instructions", "get_engineer_tool_inventory", "start_task", "record_execution", "report_engineer_work",
            "assign_engineer_correction", "record_automation_qa", "record_manual_qa",
            "get_workflow_status", "generate_final_report"],
        "execution_boundary": "The connected AI Agent executes project edits and terminal/UI actions using granted host capabilities. Intelligent System coordinates, monitors and records evidence.",
        "engineer_model": "Relevant specialists work in dependency order; every activated Engineer performs and records domain-appropriate basic self-testing before handoff.",
        "qa_roles": ["QA Automation Engineer", "QA Testing Engineer"],
        "qa_maturity": "Basic operational baseline for now; advanced QA framework/tooling is a later phase.",
        "autonomous_tool_management": {"enabled": True, "scope": "23 non-QA domain Engineers", "per_engineer_maximum": 1000, "on_demand": True, "isolated_per_engineer": True, "manager": str(TOOL_MANAGER), "policy": str(TOOL_POLICY), "routine_install_update_remove": "pre-authorized within the Engineer own Tools directory"},
        "qa_feedback": "QA may directly assign a correction to the responsible Engineer; all events are recorded and monitored centrally."
    }

@mcp.tool()
def run_self_check() -> dict[str, Any]:
    checks = {
        "python_version": platform.python_version(),
        "team_directory_exists": TEAM_DIR.is_dir(),
        "configuration_exists": CONFIG_PATH.is_file(),
        "workflow_policy_exists": WORKFLOW_FILE.is_file(),
        "tool_manager_exists": TOOL_MANAGER.is_file(),
        "tool_policy_exists": TOOL_POLICY.is_file(),
        "domain_engineer_tool_manifests_present": sum(1 for p in engineer_dirs() if p.name not in QA_ENGINEERS and (p / "Tools" / "manifest.json").is_file()) == 23,
        "domain_engineer_manifests_valid": all(
            (lambda m, p: isinstance(m, dict) and m.get("engineer") == p.name and m.get("max_managed_tools") == 1000)(
                load_json(p / "Tools" / "manifest.json", None), p)
            for p in engineer_dirs() if p.name not in QA_ENGINEERS
        ),
        "state_directory_writable": os.access(STATE_PATH.parent, os.W_OK) if STATE_PATH.parent.exists() else os.access(STATE_PATH.parent.parent, os.W_OK),
        "engineer_folder_count": len(engineer_dirs()),
        "all_engineer_instruction_files_present": bool(engineer_dirs()) and all((p / "INSTRUCTIONS.md").is_file() for p in engineer_dirs()),
        "qa_automation_instructions": (TEAM_DIR / "QA Automation Engineer" / "INSTRUCTIONS.md").is_file(),
        "qa_testing_instructions": (TEAM_DIR / "QA Testing Engineer" / "INSTRUCTIONS.md").is_file()
    }
    passed = all(checks[k] for k in ["team_directory_exists", "configuration_exists", "workflow_policy_exists",
        "tool_manager_exists", "tool_policy_exists", "domain_engineer_tool_manifests_present", "domain_engineer_manifests_valid",
        "all_engineer_instruction_files_present", "qa_automation_instructions", "qa_testing_instructions"])
    return {"status": "PASS" if passed else "FAIL", "checks": checks,
        "scope_note": "This checks server-side files only. The connected AI Agent must separately verify live MCP access, host permissions, project build and real UI/runtime behavior."}

@mcp.tool()
def list_engineers() -> list[dict[str, Any]]:
    return [{"name": p.name, "instruction_file": str((p / "INSTRUCTIONS.md").relative_to(ROOT)) if (p / "INSTRUCTIONS.md").is_file() else None,
        "instructions_available": (p / "INSTRUCTIONS.md").is_file(),
        "tool_manifest_available": (p / "Tools" / "manifest.json").is_file(),
        "tool_management_enabled": p.name not in QA_ENGINEERS and (p / "Tools" / "manifest.json").is_file()} for p in engineer_dirs()]

@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> dict[str, Any]:
    folder = safe_engineer_path(engineer_name)
    path = folder / "INSTRUCTIONS.md"
    if not path.is_file():
        raise ValueError("This Engineer has no INSTRUCTIONS.md file.")
    content = path.read_text(encoding="utf-8")
    common = WORKFLOW_FILE.read_text(encoding="utf-8") if WORKFLOW_FILE.is_file() else ""
    manifest_path = folder / "Tools" / "manifest.json"
    tool_manifest = load_json(manifest_path, {}) if engineer_name not in QA_ENGINEERS else {}
    tool_policy = TOOL_POLICY.read_text(encoding="utf-8") if TOOL_POLICY.is_file() and engineer_name not in QA_ENGINEERS else ""
    return {"engineer": engineer_name, "path": str(path.relative_to(ROOT)), "content": content,
        "shared_operating_workflow": common, "tool_manifest": tool_manifest,
        "tool_manager": str(TOOL_MANAGER) if engineer_name not in QA_ENGINEERS else None,
        "tool_policy": tool_policy}

@mcp.tool()
def get_engineer_tool_inventory(engineer_name: str) -> dict[str, Any]:
    """Read the managed tool manifest and current runtime inventory for one of the 23 domain Engineers."""
    folder = safe_engineer_path(engineer_name)
    if engineer_name in QA_ENGINEERS:
        raise ValueError("QA Engineer tool management is deferred to a later phase.")
    tools_dir = folder / "Tools"
    manifest = load_json(tools_dir / "manifest.json", None)
    if manifest is None:
        raise ValueError("This Engineer has no tool manifest.")
    inventory = load_json(tools_dir / "inventory.json", {"schema_version": 1, "engineer": engineer_name, "tools": []})
    log_path = tools_dir / "Logs" / "lifecycle.jsonl"
    lifecycle_events = []
    if log_path.is_file():
        try:
            lifecycle_events = [json.loads(line) for line in log_path.read_text(encoding="utf-8").splitlines()[-200:] if line.strip()]
        except (OSError, json.JSONDecodeError):
            lifecycle_events = [{"status": "LOG_READ_ERROR"}]
    return {"engineer": engineer_name, "maximum_tools": 1000,
        "registered_count": len(manifest.get("tools", [])), "manifest": manifest,
        "inventory": inventory, "lifecycle_events": lifecycle_events, "manager": str(TOOL_MANAGER), "policy": str(TOOL_POLICY)}

@mcp.tool()
def start_task(user_request: str, constraints: str = "") -> dict[str, Any]:
    if not user_request.strip():
        raise ValueError("user_request must not be empty.")
    data = state()
    task_id = "IS-" + uuid.uuid4().hex[:12].upper()
    task = {"task_id": task_id, "request": user_request.strip(), "constraints": constraints.strip(),
        "status": "IN_PROGRESS", "phase": "PLANNING", "created_at": now(),
        "execution": [], "engineer_work": [], "corrections": [], "qa_automation": [], "qa_manual": [],
        "final_status": "PENDING"}
    data.setdefault("tasks", []).append(task)
    data["active_task"] = task_id
    add_event(data, "TASK_STARTED", {"task_id": task_id})
    write_state(data)
    return {"task_id": task_id, "phase": "PLANNING",
        "instruction": "Read root AGENTS.md without changing protected content, read the shared ENGINEERING WORKFLOW.md and relevant Engineer instructions. Select only relevant specialists, order them by dependencies, and activate them sequentially or in safe parallel only when independent. For each activated non-QA Engineer, inspect its own Tools/manifest.json and inventory, autonomously discover/install/verify/update/remove task-relevant tools through the Autonomous Tool Management Engine within its own isolated Tools directory (maximum 1,000 logical tools per Engineer; no routine user approval; no Administrator/root or system-wide installs). Every Engineer must basic-self-test and report evidence before handoff. Then run basic QA Automation followed by basic QA Testing. QA may directly assign fixes to responsible Engineers; report every action to Intelligent System.",
        "registered_engineers": [p.name for p in engineer_dirs()],
        "activation_policy": "Relevant Engineers only; no requirement to activate all 25 for every task.",
        "qa_sequence": ["QA Automation Engineer", "QA Testing Engineer"]}

@mcp.tool()
def record_execution(summary: str, status: str, evidence: str = "", task_id: str = "") -> dict[str, Any]:
    status = status.upper()
    if status not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("status must be PASS, FAIL, or BLOCKED.")
    data = state(); task = get_task(data, task_id)
    item = {"timestamp": now(), "summary": summary, "status": status, "evidence": evidence}
    task.setdefault("execution", []).append(item); task["phase"] = "EXECUTION"
    add_event(data, "EXECUTION_RECORDED", {"task_id": task["task_id"], "status": status})
    write_state(data)
    return {"task_id": task["task_id"], "recorded": True, "execution": item}

@mcp.tool()
def report_engineer_work(engineer_name: str, summary: str, status: str,
    self_test_status: str, self_test_evidence: str = "", handoff_to: str = "",
    correction_id: str = "", task_id: str = "") -> dict[str, Any]:
    """Record an Engineer's work, mandatory basic self-test, handoff and optional correction completion."""
    safe_engineer_path(engineer_name)
    status = status.upper(); self_test_status = self_test_status.upper()
    if status not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("status must be PASS, FAIL, or BLOCKED.")
    if self_test_status not in {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}:
        raise ValueError("self_test_status must be PASS, FAIL, BLOCKED, or NOT_RUN.")
    if status == "PASS" and self_test_status != "PASS":
        raise ValueError("An Engineer cannot report completed PASS without a passing basic self-test.")
    data = state(); task = get_task(data, task_id)
    item = {"timestamp": now(), "engineer": engineer_name, "summary": summary, "status": status,
        "self_test_status": self_test_status, "self_test_evidence": self_test_evidence,
        "handoff_to": handoff_to or None, "correction_id": correction_id or None}
    task.setdefault("engineer_work", []).append(item)
    if correction_id:
        for correction in task.setdefault("corrections", []):
            if correction.get("correction_id") == correction_id and correction.get("target_engineer") == engineer_name:
                correction["status"] = "RESUBMITTED_FOR_QA" if status == "PASS" and self_test_status == "PASS" else "IN_PROGRESS"
                correction["updated_at"] = now()
    task["phase"] = "ENGINEER_HANDOFF"
    add_event(data, "ENGINEER_WORK_RECORDED", {"task_id": task["task_id"], "engineer": engineer_name,
        "status": status, "self_test_status": self_test_status, "handoff_to": handoff_to or None})
    write_state(data)
    return {"task_id": task["task_id"], "recorded": True, "engineer_work": item}

@mcp.tool()
def assign_engineer_correction(reporter_role: str, target_engineer: str, issue: str,
    evidence: str = "", severity: str = "MEDIUM", task_id: str = "") -> dict[str, Any]:
    """Allow QA to directly route a defect to its responsible Engineer while centrally recording it."""
    safe_engineer_path(target_engineer)
    if reporter_role not in {"QA Automation Engineer", "QA Testing Engineer", "Intelligent System"}:
        raise ValueError("Only QA roles or Intelligent System may create a correction assignment.")
    severity = severity.upper()
    if severity not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
        raise ValueError("severity must be LOW, MEDIUM, HIGH, or CRITICAL.")
    if not issue.strip():
        raise ValueError("issue must not be empty.")
    data = state(); task = get_task(data, task_id)
    item = {"correction_id": "FIX-" + uuid.uuid4().hex[:10].upper(), "created_at": now(),
        "reporter": reporter_role, "target_engineer": target_engineer, "issue": issue.strip(),
        "evidence": evidence, "severity": severity, "status": "ASSIGNED"}
    task.setdefault("corrections", []).append(item)
    add_event(data, "DIRECT_QA_CORRECTION_ASSIGNED", {"task_id": task["task_id"], **item})
    write_state(data)
    return {"task_id": task["task_id"], **item,
        "next_action": "Reactivate the target Engineer now. The Engineer must fix the issue, perform basic self-testing, call report_engineer_work with this correction_id, and return the fix for QA re-testing. Intelligent System has recorded and is monitoring this assignment."}

def record_qa(kind: str, summary: str, status: str, evidence: str, task_id: str) -> dict[str, Any]:
    status = status.upper()
    if status not in {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}:
        raise ValueError("status must be PASS, FAIL, BLOCKED, or NOT_RUN.")
    data = state(); task = get_task(data, task_id)
    key = "qa_automation" if kind == "automation" else "qa_manual"
    role = "QA Automation Engineer" if kind == "automation" else "QA Testing Engineer"
    item = {"timestamp": now(), "engineer": role, "summary": summary, "status": status, "evidence": evidence}
    task.setdefault(key, []).append(item); task["phase"] = "QA_AUTOMATION" if kind == "automation" else "QA_TESTING"
    add_event(data, "QA_RESULT_RECORDED", {"task_id": task["task_id"], "engineer": role, "status": status})
    write_state(data)
    return {"task_id": task["task_id"], "recorded": True, "result": item}

@mcp.tool()
def record_automation_qa(summary: str, status: str, evidence: str = "", task_id: str = "") -> dict[str, Any]:
    """Record basic automated checks actually run; advanced QA framework expansion is deferred."""
    return record_qa("automation", summary, status, evidence, task_id)

@mcp.tool()
def record_manual_qa(summary: str, status: str, evidence: str = "", task_id: str = "") -> dict[str, Any]:
    """Record basic manual/runtime checks actually performed; advanced QA expansion is deferred."""
    return record_qa("manual", summary, status, evidence, task_id)

@mcp.tool()
def get_workflow_status(task_id: str = "") -> dict[str, Any]:
    return get_task(state(), task_id)

@mcp.tool()
def generate_final_report(task_id: str = "") -> dict[str, Any]:
    data = state(); task = get_task(data, task_id)
    execution = task.get("execution", []); engineer_work = task.get("engineer_work", [])
    automation = task.get("qa_automation", []); manual = task.get("qa_manual", [])
    corrections = task.get("corrections", [])
    engineer_checks_pass = bool(engineer_work) and all(x["status"] == "PASS" and x["self_test_status"] == "PASS" for x in engineer_work)
    qa_pass = bool(automation and manual) and all(x["status"] == "PASS" for x in automation + manual)
    execution_pass = bool(execution) and all(x["status"] == "PASS" for x in execution)
    open_fixes = [x for x in corrections if x["status"] not in {"RESUBMITTED_FOR_QA", "CLOSED"}]
    all_pass = execution_pass and engineer_checks_pass and qa_pass and not open_fixes
    statuses = [x["status"] for x in execution + engineer_work + automation + manual]
    final_status = "PASS" if all_pass else ("FAIL" if "FAIL" in statuses else "BLOCKED")
    task["final_status"] = final_status
    task["status"] = "COMPLETED" if final_status == "PASS" else "NEEDS_ATTENTION"
    task["phase"] = "FINAL_REPORT"; task["completed_at"] = now()
    add_event(data, "FINAL_REPORT_GENERATED", {"task_id": task["task_id"], "final_status": final_status})
    write_state(data)
    return {"task_id": task["task_id"], "final_status": final_status, "request": task["request"],
        "execution": execution, "engineer_work": engineer_work, "qa_automation": automation,
        "qa_testing": manual, "corrections": corrections,
        "rule": "PASS requires execution PASS, every recorded Engineer self-test PASS, both QA stages PASS, and no unresolved correction assignments."}

if __name__ == "__main__":
    mcp.run(transport="stdio")
