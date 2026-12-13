from __future__ import annotations

import json
import os
import platform
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

ROOT = Path(os.environ.get("AGENTIX_FRAMEWORK_ROOT", Path(__file__).resolve().parents[2])).resolve()
TEAM_DIR = ROOT / "Intelligent System" / "Engineer Team"
MCP_SERVER_DIR = Path(__file__).resolve().parent
ENGINE_DIR = ROOT / "Intelligent System" / "Intelligence Engine"
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))
from Coordination.coordinator import Coordinator
from Core.engine import AutonomousIntelligentEngine

CONFIG_PATH = MCP_SERVER_DIR / "intelligent_system.config.json"
STATE_PATH = Path(os.environ.get("INTELLIGENT_SYSTEM_STATE", MCP_SERVER_DIR / ".intelligent_system_state.json"))
ENGINE_RUNTIME = AutonomousIntelligentEngine(ENGINE_DIR / "Runtime" / "autonomous_engine.db")
VERSION = "1.8.0"
WORKFLOW_FILE = TEAM_DIR / "ENGINEERING WORKFLOW.md"
EXPECTED_DOMAIN_ENGINEERS = [
    "AI-ML Engineer",
    "Architecture Engineer",
    "Backend Engineer",
    "Blockchain Engineer",
    "Cross-Platform Engineer",
    "Database Engineer",
    "DevOps Engineer",
    "Digital Twin Engineer",
    "Frontend Engineer",
    "Geospatial Systems Engineer",
    "Governance Engineer",
    "Knowledge Engineer",
    "Networking Engineer",
    "Observability Engineer",
    "Performance Engineer",
    "Privacy Engineer",
    "Quantum Computing Engineer",
    "Release Engineer",
    "Reliability Engineer",
    "Robotics Engineer",
    "Security Engineer",
    "Sustaining Engineer",
    "UI-UX Engineer",
]
EXPECTED_QA_ENGINEERS = [
    "QA Automation Engineer",
    "QA Testing Engineer",
]
EXPECTED_ENGINEERS = EXPECTED_DOMAIN_ENGINEERS + EXPECTED_QA_ENGINEERS
MCP_TOOL_NAMES = [
    "system_status",
    "get_system_capabilities",
    "run_self_check",
    "verify_readiness",
    "autonomous_engine_step",
    "list_engineers",
    "get_engineer_instructions",
    "start_task",
    "record_execution",
    "report_engineer_work",
    "assign_engineer_correction",
    "record_automation_qa",
    "record_manual_qa",
    "get_workflow_status",
    "generate_final_report",
    "record_readiness_audit",
    "plan_work_packages",
    "get_ready_work_batch",
    "self_evolve",
]
QA_ENGINEERS = set(EXPECTED_QA_ENGINEERS)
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
    """Return only the canonical 25 Engineer folders, in registry order."""
    return [TEAM_DIR / name for name in EXPECTED_ENGINEERS if (TEAM_DIR / name).is_dir()]

def registry_snapshot() -> dict[str, Any]:
    actual = {p.name for p in TEAM_DIR.iterdir() if p.is_dir()} if TEAM_DIR.is_dir() else set()
    expected = set(EXPECTED_ENGINEERS)
    return {
        "expected_count": len(EXPECTED_ENGINEERS), "actual_count": len(actual),
        "registered_count": sum((TEAM_DIR / name).is_dir() for name in EXPECTED_ENGINEERS),
        "missing": sorted(expected - actual), "unexpected": sorted(actual - expected),
        "exact_match": actual == expected and len(EXPECTED_ENGINEERS) == 25,
        "domain_engineer_count": len(EXPECTED_DOMAIN_ENGINEERS), "qa_engineer_count": len(EXPECTED_QA_ENGINEERS),
        "domain_engineers": list(EXPECTED_DOMAIN_ENGINEERS), "qa_engineers": list(EXPECTED_QA_ENGINEERS)
    }

def safe_engineer_path(name: str) -> Path:
    if name not in EXPECTED_ENGINEERS:
        raise ValueError("Unknown Engineer: name is not in the canonical 25-Engineer registry.")
    candidate = (TEAM_DIR / name).resolve()
    if candidate.parent != TEAM_DIR.resolve() or not candidate.is_dir():
        raise ValueError("Registered Engineer folder is missing.")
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
    registry = registry_snapshot()
    ready = TEAM_DIR.is_dir() and CONFIG_PATH.is_file() and WORKFLOW_FILE.is_file() and registry["exact_match"]
    return {
        "status": "READY" if ready else "DEGRADED",
        "status_scope": "SERVER_BASELINE_ONLY; overall_readiness is reported separately and requires a fresh evidence-backed host audit.",
        "server": "Intelligent System", "version": VERSION, "transport": "stdio (host-configured)",
        "project_root": str(ROOT), "engineer_team_directory_exists": TEAM_DIR.is_dir(),
        "engineer_folder_count": registry["actual_count"], "expected_engineer_count": 25,
        "registered_engineer_count": registry["registered_count"], "missing_engineers": registry["missing"],
        "unexpected_engineers": registry["unexpected"], "mcp_tool_count": len(MCP_TOOL_NAMES),
        "mcp_tool_count_scope": "Intelligent System server only; excludes tools from other connected MCP servers",
        "workflow_policy_exists": WORKFLOW_FILE.is_file(), "engineer_owned_tools": True,
        "active_task": current.get("active_task"),
        "overall_readiness": (current.get("readiness_audit") or {}).get("status", "NOT_VERIFIED"),
        "readiness_recorded_at": (current.get("readiness_audit") or {}).get("recorded_at"),
        "timestamp": now()
    }

@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    return {
        "mcp_server": "Intelligent System", "agent_neutral": False, "configured_mcp_client": "Kilo Code",
        "supported_hosts": "Kilo Code connected through its local stdio MCP client",
        "workflow_tools": list(MCP_TOOL_NAMES),
        "mcp_tool_count": len(MCP_TOOL_NAMES),
        "mcp_tool_count_scope": "Intelligent System server only; tools from other MCP servers are separate.",
        "execution_boundary": "The Intelligence Engine is the sole workflow authority: it analyzes, plans, assesses all 23 Domain Engineers, creates dependency-aware work packages and bounded dispatch batches, monitors Kilo Code/MCP health, diagnoses failures, interprets evidence, enforces QA gates and declares the final result. Kilo Code is the direct MCP-connected host executor; it dispatches work packages through its own supported agent/task capabilities and reports results through MCP. There is no AgentAdapter or reverse host callback. The MCP Server exposes the workflow API and evidence journal but does not execute host commands or grant permissions.",
        "engineer_model": "All 23 Domain Engineers must provide one quick evidence-backed domain assessment. Only relevant Domain Engineers implement and self-verify. QA Automation Engineer performs automated QA after integration, followed by QA Testing Engineer for manual/runtime QA. One Intelligence Engine monitors activation, execution, connection health, requirements, evidence and recovery throughout.",
        "qa_roles": ["QA Automation Engineer", "QA Testing Engineer"],
        "qa_maturity": "Basic operational baseline for now; advanced QA framework/tooling is a later phase.",
        "engineer_tool_ownership": "Every Engineer independently selects, installs, configures, verifies, updates, and maintains its own tools in its own Tools directory. No central tool manager or fixed tool-count limit.",
        "qa_feedback": "QA correction assignments are submitted through this API and recorded. The Intelligence Engine owns prioritization, monitoring and next-step decisions.",
        "self_evolving_intelligence": "The existing Autonomous Intelligent Engine discovers improvement needs, creates evidence-backed improvement work, dispatches authorized implementation to Kilo Code, records outcomes and preserves validated lessons. It is not a separate Engine."
    }

@mcp.tool()
def run_self_check() -> dict[str, Any]:
    registry = registry_snapshot()
    instruction_files = {name: (TEAM_DIR / name / "INSTRUCTIONS.md").is_file() for name in EXPECTED_ENGINEERS}
    tools_directories = {name: (TEAM_DIR / name / "Tools").is_dir() for name in EXPECTED_ENGINEERS}
    manifest_files = {name: (TEAM_DIR / name / "Tools" / "manifest.json").is_file() for name in EXPECTED_ENGINEERS}
    manifest_validity: dict[str, bool] = {}
    for name in EXPECTED_ENGINEERS:
        manifest = load_json(TEAM_DIR / name / "Tools" / "manifest.json", None)
        manifest_validity[name] = isinstance(manifest, dict) and manifest.get("engineer") == name and isinstance(manifest.get("tools"), list)
    config_data = load_json(CONFIG_PATH, None)
    checks = {
        "team_directory_exists": TEAM_DIR.is_dir(),
        "configuration_exists": CONFIG_PATH.is_file(),
        "configuration_json_valid": isinstance(config_data, dict),
        "mcp_tool_contract_matches_configuration": (
            isinstance(config_data, dict)
            and config_data.get("mcp", {}).get("expected_tools") == MCP_TOOL_NAMES
            and config_data.get("mcp", {}).get("expected_tool_count") == len(MCP_TOOL_NAMES)
        ),
        "workflow_policy_exists": WORKFLOW_FILE.is_file(),
        "exactly_25_expected_engineer_folders": registry["exact_match"],
        "all_23_domain_engineers_registered": registry["domain_engineer_count"] == 23 and all((TEAM_DIR / n).is_dir() for n in EXPECTED_DOMAIN_ENGINEERS),
        "both_qa_engineers_registered": registry["qa_engineer_count"] == 2 and all((TEAM_DIR / n).is_dir() for n in EXPECTED_QA_ENGINEERS),
        "all_25_instruction_files_present": all(instruction_files.values()),
        "all_25_tools_directories_present": all(tools_directories.values()),
        "all_25_tool_manifests_present": all(manifest_files.values()),
        "all_25_tool_manifests_valid": all(manifest_validity.values()),
        "state_directory_writable": os.access(STATE_PATH.parent, os.W_OK) if STATE_PATH.parent.exists() else os.access(STATE_PATH.parent.parent, os.W_OK),
    }
    passed = all(checks.values())
    return {
        "status": "PASS" if passed else "FAIL", "checks": checks, "engineer_registry": registry,
        "manifest_invalid_or_missing": [name for name in EXPECTED_ENGINEERS if not manifest_validity[name]],
        "instruction_files_missing": [name for name, ok in instruction_files.items() if not ok],
        "tools_directories_missing": [name for name, ok in tools_directories.items() if not ok],
        "tool_manifests_missing": [name for name, ok in manifest_files.items() if not ok],
        "mcp_tool_contract": {"count": len(MCP_TOOL_NAMES), "names": list(MCP_TOOL_NAMES)},
        "scope_note": "This verifies server-side files and the canonical registry. A successful call proves this MCP server is reachable. The connected AI Agent must compare the host-discovered tools/list with mcp_tool_contract; the server cannot inspect the host client's aggregate tools from other MCP servers, host permissions, project builds, or real UI behavior."
    }

@mcp.tool()
def verify_readiness() -> dict[str, Any]:
    """Run the complete non-destructive Intelligent System readiness audit; never edits project files."""
    checks = run_self_check()
    return {
        "readiness": "SERVER_BASELINE_PASS_HOST_AUDIT_REQUIRED" if checks["status"] == "PASS" else "NOT_READY",
        "audit_mode": "READ_ONLY_NO_CODING", "server_self_check": checks,
        "mcp_connection": {
            "live_tool_invocation_confirmed": True, "expected_tool_count": len(MCP_TOOL_NAMES),
            "expected_tool_names": list(MCP_TOOL_NAMES), "host_tool_discovery_must_be_compared": True,
            "note": "The connected AI Agent must compare its actual MCP tools/list with this exact list and report any missing or extra Intelligent System tools. Other MCP servers' tools are not included in this count."
        },
        "next_step": "Do not declare overall READY from this read-only server check. The connected Agent must perform host-side probes, then call record_readiness_audit with the complete evidence-backed audit. Any failed check must be diagnosed, repaired and rechecked before product development."
    }

@mcp.tool()
def record_readiness_audit(audit_json: str) -> dict[str, Any]:
    """Persist a live host readiness audit; READY requires evidence for every mandatory gate and all 25 Engineers."""
    audit = json.loads(audit_json)
    if not isinstance(audit, dict) or not isinstance(audit.get("checks"), dict):
        raise ValueError("audit_json must contain a checks object.")

    required = [
        "mcp_server_connection", "mcp_tool_discovery", "mcp_tool_invocation",
        "agent_health", "engineer_registry", "engineer_activation",
        "qa_automation_tools", "qa_testing_tools", "project_structure",
        "project_read", "project_write", "terminal_process_execution",
    ]
    if audit.get("gui_application_applicable") is True:
        required.append("gui_application_interaction")
    if audit.get("build_launch_applicable") is True:
        required.append("debug_release_build_launch")

    checks = audit["checks"]
    failed = []
    for name in required:
        item = checks.get(name)
        if not isinstance(item, dict) or str(item.get("status", "")).upper() != "PASS":
            failed.append(name)
            continue
        if not isinstance(item.get("evidence"), str) or not item["evidence"].strip():
            failed.append(name + ":evidence")

    activation = checks.get("engineer_activation", {})
    engineer_rows = activation.get("engineers", []) if isinstance(activation, dict) else []
    observed = {
        row.get("name"): row
        for row in engineer_rows
        if isinstance(row, dict) and isinstance(row.get("name"), str)
    }
    if set(observed) != set(EXPECTED_ENGINEERS):
        failed.append("engineer_activation:all_25_required")
    else:
        for name in EXPECTED_ENGINEERS:
            row = observed[name]
            if str(row.get("status", "")).upper() not in {"PASS", "ACTIVE"}:
                failed.append("engineer_activation:" + name)
            if not isinstance(row.get("evidence"), str) or not row["evidence"].strip():
                failed.append("engineer_evidence:" + name)

    result_status = "PASS" if not failed else "NOT_READY"
    data = state()
    record = {
        "status": result_status,
        "failed_checks": sorted(set(failed)),
        "audit": audit,
        "recorded_at": now(),
    }
    data["readiness_audit"] = record
    add_event(data, "READINESS_AUDIT_RECORDED", {
        "status": result_status,
        "failed_checks": record["failed_checks"],
    })
    write_state(data)
    return {
        "readiness": "READY" if result_status == "PASS" else "NOT_READY",
        "status": result_status,
        "failed_checks": record["failed_checks"],
        "recorded_at": record["recorded_at"],
        "rule": "The MCP Server stores the audit only. The Intelligence Engine/connected Agent must perform actual probes and repairs. A recorded PASS is valid only when every required check and all 25 Engineer responses include fresh evidence.",
    }


@mcp.tool()
def autonomous_engine_step(operation: str, details: str = "", status: str = "",
    evidence: str = "", root_cause: str = "", repair_plan: str = "",
    task_id: str = "") -> dict[str, Any]:
    """Record an Engine-directed diagnose/repair/recovery/re-verification cycle.

    The Engine chooses operations and interprets evidence. This MCP adapter validates
    the submitted record and persists it; the connected AI Agent performs host actions.
    """
    allowed = {"begin", "diagnosis", "repair", "verification", "blocker"}
    operation = operation.strip().lower()
    if operation not in allowed:
        raise ValueError(f"operation must be one of: {', '.join(sorted(allowed))}")
    data = state()
    task = get_task(data, task_id)
    cycles = task.setdefault("autonomous_engine", [])
    cycle = cycles[-1] if cycles and cycles[-1].get("status") != "READY" else None

    if operation == "begin":
        cycle = {
            "cycle_id": "AUTO-" + uuid.uuid4().hex[:10].upper(),
            "status": "AUDITING", "attempt": 0, "created_at": now(),
            "findings": [], "repairs": [], "verifications": [], "blockers": []
        }
        cycles.append(cycle)
        task["phase"] = "AUTONOMOUS_AUDIT"
        next_action = "Prepare the task and acceptance criteria, then activate all 25 Engineers for one quick ordered assessment. Monitor every activation/response, the connected AI Agent, MCP tool discovery/invocation, execution progress, requirements and evidence throughout. Coordinate safe retries, reactivation, reconnection or corrections when failures occur. After all 23 Domain Engineer work and basic self-checks, run QA Automation then QA Testing, verify all evidence, and generate the final report. The Engine coordinates and monitors; the connected AI Agent or an independent authorized host recovery service performs actual file/process/terminal actions. Never claim a disconnected host was recovered without fresh evidence."
    else:
        if cycle is None:
            raise ValueError("No active autonomous cycle. Call operation='begin' first.")
        if operation == "diagnosis":
            if not root_cause.strip() or not repair_plan.strip():
                raise ValueError("diagnosis requires a specific root_cause and repair_plan.")
            finding = {"timestamp": now(), "root_cause": root_cause.strip(),
                "repair_plan": repair_plan.strip(), "details": details, "status": "DIAGNOSED"}
            cycle["findings"].append(finding)
            cycle["status"] = "REPAIR_PENDING"
            next_action = "Execute the repair_plan using granted host capabilities. Prefer the smallest reversible change, preserve user data and protected instructions, and record exact evidence with operation='repair'."
        elif operation == "repair":
            normalized = status.upper()
            if normalized not in {"PASS", "FAIL", "BLOCKED"}:
                raise ValueError("repair status must be PASS, FAIL, or BLOCKED.")
            cycle["attempt"] += 1
            item = {"timestamp": now(), "status": normalized, "details": details,
                "evidence": evidence, "repair_plan": repair_plan or None}
            cycle["repairs"].append(item)
            if normalized == "PASS":
                cycle["status"] = "REVERIFY_PENDING"
                next_action = "Re-run the exact failed check plus relevant regression checks. Do not treat a successful repair command as proof that the issue is fixed; call operation='verification' with actual test evidence."
            elif normalized == "FAIL":
                cycle["status"] = "DIAGNOSIS_PENDING"
                next_action = "Repair did not work. Analyze the new evidence, identify why the attempted fix failed, choose a materially different or safer strategy, and call operation='diagnosis' with the updated root cause and plan. Do not repeat an unchanged failed action."
            else:
                cycle["status"] = "BLOCKED"
                cycle["blockers"].append({"timestamp": now(), "details": details, "evidence": evidence})
                next_action = "A required permission or capability is genuinely unavailable. First attempt recovery through any already-authorized Kilo Code/client path, continue unaffected work, and identify the smallest missing grant only for the affected operation. Never bypass safeguards or claim the missing grant exists."
        elif operation == "verification":
            normalized = status.upper()
            if normalized not in {"PASS", "FAIL", "BLOCKED"}:
                raise ValueError("verification status must be PASS, FAIL, or BLOCKED.")
            item = {"timestamp": now(), "status": normalized, "details": details, "evidence": evidence}
            cycle["verifications"].append(item)
            if normalized == "PASS":
                cycle["status"] = "READY"
                cycle["completed_at"] = now()
                next_action = "This autonomous cycle's declared checks passed. Confirm all required readiness domains and task-level QA gates also have current evidence before reporting overall READY."
            elif normalized == "FAIL":
                cycle["status"] = "DIAGNOSIS_PENDING"
                next_action = "Verification failed. Diagnose the actual remaining/root cause, create a corrected repair plan, and continue the cycle. Do not report READY."
            else:
                cycle["status"] = "BLOCKED"
                cycle["blockers"].append({"timestamp": now(), "details": details, "evidence": evidence})
                next_action = "Verification depends on an unavailable external prerequisite. Continue all unaffected checks, try permitted recovery, and report only the affected check as blocked with the exact missing prerequisite."
        else:
            cycle["status"] = "BLOCKED"
            cycle["blockers"].append({"timestamp": now(), "details": details, "evidence": evidence})
            next_action = "Record the exact affected operation, attempt only permitted recovery, continue unrelated work, and do not bypass security or permissions."

    add_event(data, "AUTONOMOUS_ENGINE_STEP", {
        "task_id": task["task_id"], "cycle_id": cycle["cycle_id"],
        "operation": operation, "cycle_status": cycle["status"]
    })
    write_state(data)
    return {
        "task_id": task["task_id"], "cycle": cycle,
        "next_action": next_action,
        "execution_boundary": "The single Intelligence Engine plans, monitors, diagnoses, coordinates recovery and verifies evidence; it does not implement project code or execute host commands. The connected AI Agent performs permitted implementation and host actions. If the Agent or MCP Server is disconnected, an independent host-side watchdog, service manager or separate recovery channel is required to restore communication; verify recovery before continuing.",
        "safety": "No arbitrary privileged/system-wide actions, credential access, destructive changes, production actions or irreversible operations without the required authorization. Never mark a check PASS without fresh evidence."
    }



@mcp.tool()
def self_evolve(
    operation: str,
    request: str = "",
    problem: str = "",
    evidence: str = "",
    proposed_change: str = "",
    test_plan: str = "",
    rollback_plan: str = "",
    risk: str = "LOW",
    engine_task_id: str = "",
    improvement_id: str = "",
    status: str = "",
    execution_evidence: str = "",
    test_evidence: str = "",
    lesson: str = "",
    limit: int = 100,
) -> dict[str, Any]:
    """Use the existing Intelligence Engine's persistent self-improvement and learning workflow.

    Kilo Code executes returned work within its granted host permissions; this
    tool never performs host-side edits itself.
    """
    action = operation.strip().lower()
    if action == "discover":
        if not engine_task_id:
            if not request.strip():
                raise ValueError("request is required when creating a self-improvement task.")
            created = ENGINE_RUNTIME.create_task(request)
            engine_task_id = created["task_id"]
        return {
            "task_id": engine_task_id,
            "improvement": ENGINE_RUNTIME.discover_improvement(
                engine_task_id, problem, evidence, proposed_change,
                test_plan, rollback_plan, risk,
            ),
            "engine_authority": "Autonomous Intelligent Engine",
            "execution_owner": "Kilo Code",
        }
    if action == "outcome":
        if not engine_task_id or not improvement_id:
            raise ValueError("engine_task_id and improvement_id are required for outcome.")
        return ENGINE_RUNTIME.record_improvement_outcome(
            engine_task_id, improvement_id, status,
            execution_evidence, test_evidence, lesson,
        )
    if action == "lessons":
        return {
            "validated_lessons": ENGINE_RUNTIME.relevant_lessons(limit),
            "count": len(ENGINE_RUNTIME.relevant_lessons(limit)),
        }
    raise ValueError("operation must be discover, outcome, or lessons.")

@mcp.tool()
def list_engineers() -> list[dict[str, Any]]:
    return [{
        "name": name, "category": "QA" if name in QA_ENGINEERS else "Domain",
        "registered": (TEAM_DIR / name).is_dir(),
        "instruction_file": str((TEAM_DIR / name / "INSTRUCTIONS.md").relative_to(ROOT)) if (TEAM_DIR / name / "INSTRUCTIONS.md").is_file() else None,
        "instructions_available": (TEAM_DIR / name / "INSTRUCTIONS.md").is_file(),
        "tools_directory_available": (TEAM_DIR / name / "Tools").is_dir(),
        "tool_manifest_available": (TEAM_DIR / name / "Tools" / "manifest.json").is_file()
    } for name in EXPECTED_ENGINEERS]

@mcp.tool()
def get_engineer_instructions(engineer_name: str) -> dict[str, Any]:
    folder = safe_engineer_path(engineer_name)
    path = folder / "INSTRUCTIONS.md"
    if not path.is_file():
        raise ValueError("This Engineer has no INSTRUCTIONS.md file.")
    content = path.read_text(encoding="utf-8")
    common = WORKFLOW_FILE.read_text(encoding="utf-8") if WORKFLOW_FILE.is_file() else ""
    manifest_path = folder / "Tools" / "manifest.json"
    tool_manifest = load_json(manifest_path, {}) if manifest_path.is_file() else {}
    return {"engineer": engineer_name, "path": str(path.relative_to(ROOT)), "content": content,
        "shared_operating_workflow": common, "tool_manifest": tool_manifest,
        "tools_directory": str((folder / "Tools").relative_to(ROOT)),
        "tool_ownership": "The Engineer independently owns and manages its own tools; no central tool manager is used."}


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
        "instruction": "Start the Intelligence Engine using autonomous_engine_step with operation begin. Apply Autonomous Self-Evolving Intelligence continuously: inspect the system and project, discover missing or failing capabilities, reason about root causes, reuse validated lessons, and decide what to repair, extend, configure or create. For each justified improvement, use self_evolve(operation='discover') to create an evidence-backed proposal and dispatch the smallest safe implementation to the responsible Engineer/Kilo Code; after execution and tests, use self_evolve(operation='outcome') to preserve the result and validated lesson. Audit readiness, diagnose failures from evidence, plan and execute safe repairs through granted host capabilities, and repeat diagnosis, repair, recovery and re-verification until all required checks pass or a genuine external/safety blocker is recorded. Never repeat an unchanged failed repair or claim READY without fresh evidence. Then read root AGENTS.md without changing protected content, read the shared ENGINEERING WORKFLOW.md and all 25 Engineer instructions. Obtain one quick, evidence-backed assessment from each of the 23 Domain Engineers for every task; do not include QA roles in this domain assessment pass. Only relevant Domain Engineers implement, with dependencies ordered and safe independent work in parallel. After integration, run QA Automation Engineer and then QA Testing Engineer. For every activated Engineer, inspect its own Tools/manifest.json and inventory, independently decide which task-relevant tools are needed, and discover/install/configure/verify/update/replace/remove them within its own Tools directory or project-local environment. There is no central tool manager, no fixed tool-count limit, and no routine user approval for safe actions within granted permissions. Never modify another Engineer’s tools or perform privileged/system-wide installation without authorization. Every Engineer must basic-self-test and report evidence before handoff. Then run basic QA Automation followed by basic QA Testing. QA may directly assign fixes to responsible Engineers; report every action to Intelligent System.",
        "registered_engineers": list(EXPECTED_ENGINEERS),
        "assessment_policy": "All 23 Domain Engineers perform one quick, evidence-backed assessment for every task. QA Automation Engineer and QA Testing Engineer are separate final QA stages after domain integration.",
        "activation_policy": "Only relevant Engineers implement; others record no implementation need without creating artificial work.",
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
    """Record a QA correction assignment; the Engine owns prioritization and workflow decisions."""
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
    """Persist evidence for automated QA actually performed under Engine direction."""
    return record_qa("automation", summary, status, evidence, task_id)

@mcp.tool()
def record_manual_qa(summary: str, status: str, evidence: str = "", task_id: str = "") -> dict[str, Any]:
    """Persist evidence for manual/runtime QA actually performed under Engine direction."""
    return record_qa("manual", summary, status, evidence, task_id)

@mcp.tool()
def get_workflow_status(task_id: str = "") -> dict[str, Any]:
    return get_task(state(), task_id)

@mcp.tool()
def generate_final_report(task_id: str = "", engine_final_status: str = "") -> dict[str, Any]:
    """Assemble recorded evidence and persist the Engine's final decision.

    The MCP layer computes transparent gate facts only. The Autonomous Intelligent
    Engine owns the PASS/FAIL/BLOCKED decision and must submit it explicitly.
    """
    data = state()
    task = get_task(data, task_id)
    execution = task.get("execution", [])
    engineer_work = task.get("engineer_work", [])
    automation = task.get("qa_automation", [])
    manual = task.get("qa_manual", [])
    corrections = task.get("corrections", [])

    engineer_checks_pass = bool(engineer_work) and all(
        item["status"] == "PASS" and item["self_test_status"] == "PASS"
        for item in engineer_work
    )
    qa_pass = bool(automation and manual) and all(
        item["status"] == "PASS" for item in automation + manual
    )
    execution_pass = bool(execution) and all(
        item["status"] == "PASS" for item in execution
    )
    open_fixes = [
        item for item in corrections
        if item["status"] not in {"RESUBMITTED_FOR_QA", "CLOSED"}
    ]
    autonomous_cycles = task.get("autonomous_engine", [])
    autonomous_engine_pass = (
        bool(autonomous_cycles)
        and autonomous_cycles[-1].get("status") == "READY"
    )
    gate_checks = {
        "execution_pass_with_evidence": execution_pass,
        "recorded_engineer_self_tests_pass": engineer_checks_pass,
        "qa_automation_and_manual_pass": qa_pass,
        "autonomous_engine_cycle_verified": autonomous_engine_pass,
        "no_unresolved_corrections": not open_fixes,
    }
    all_pass = all(gate_checks.values())

    requested_status = engine_final_status.strip().upper()
    if requested_status and requested_status not in {"PASS", "FAIL", "BLOCKED"}:
        raise ValueError("engine_final_status must be PASS, FAIL, BLOCKED, or empty.")
    if requested_status == "PASS" and not all_pass:
        raise ValueError("Engine cannot persist PASS because one or more evidence gates are not satisfied.")

    final_status = requested_status or "ENGINE_DECISION_REQUIRED"
    if requested_status:
        task["final_status"] = requested_status
        task["status"] = "COMPLETED" if requested_status == "PASS" else "NEEDS_ATTENTION"
        task["phase"] = "FINAL_REPORT"
        task["completed_at"] = now()
        add_event(data, "ENGINE_FINAL_DECISION_RECORDED", {
            "task_id": task["task_id"],
            "final_status": requested_status,
            "gate_checks": gate_checks,
        })
        write_state(data)

    return {
        "task_id": task["task_id"],
        "final_status": final_status,
        "engine_decision_required": not bool(requested_status),
        "gate_checks": gate_checks,
        "request": task["request"],
        "execution": execution,
        "engineer_work": engineer_work,
        "qa_automation": automation,
        "qa_testing": manual,
        "corrections": corrections,
        "autonomous_engine": autonomous_cycles,
        "rule": "The Intelligence Engine owns the final PASS/FAIL/BLOCKED decision. The MCP layer only reports evidence gate facts and stores the Engine's explicit decision. PASS is rejected unless every evidence gate is satisfied.",
    }


@mcp.tool()
def plan_work_packages(assessments_json: str, max_parallel: int = 4, task_id: str = "") -> dict[str, Any]:
    """Validate all 23 Domain Engineer assessments and create an adapter-free work plan.

    This tool plans only. Kilo Code executes the returned packages through its
    own host/agent capabilities and reports fresh evidence through MCP.
    """
    assessments = json.loads(assessments_json)
    planner = Coordinator(max_parallel=max_parallel)
    validated = planner.validate_assessments(assessments)
    packages = planner.build_work_packages(validated)
    plan = {
        "plan_id": "PLAN-" + uuid.uuid4().hex[:10].upper(),
        "created_at": now(),
        "assessment_count": len(validated),
        "work_package_count": len(packages),
        "max_parallel": max_parallel,
        "work_packages": packages,
        "execution_owner": "Kilo Code through the connected MCP client",
        "execution_mode": "BOUNDED_PARALLEL_WHEN_HOST_SUPPORTS_IT",
    }
    if task_id:
        data = state()
        task = get_task(data, task_id)
        task["work_plan"] = plan
        add_event(data, "WORK_PACKAGE_PLAN_CREATED", {
            "task_id": task["task_id"], "plan_id": plan["plan_id"],
            "work_package_count": len(packages), "max_parallel": max_parallel,
        })
        write_state(data)
    return {
        "status": "PLAN_READY",
        **plan,
        "next_step": "Kilo Code must dispatch independent ready packages using its supported parallel-agent/task capabilities. Call get_ready_work_batch after each completion checkpoint. Do not claim concurrent execution without overlapping live execution evidence.",
    }


@mcp.tool()
def get_ready_work_batch(
    packages_json: str,
    completed_package_ids_json: str = "[]",
    running_package_ids_json: str = "[]",
    max_parallel: int = 4,
) -> dict[str, Any]:
    """Return the next dependency-safe batch for Kilo Code to execute."""
    packages = json.loads(packages_json)
    completed = json.loads(completed_package_ids_json)
    running = json.loads(running_package_ids_json)
    if not isinstance(packages, list) or not isinstance(completed, list) or not isinstance(running, list):
        raise ValueError("Packages, completed IDs and running IDs must be JSON arrays.")
    batch = Coordinator(max_parallel=max_parallel).next_execution_batch(
        packages, completed=completed, running=running
    )
    return {
        "status": "BATCH_READY" if batch else "NO_CURRENTLY_READY_PACKAGE",
        "dispatch_owner": "Kilo Code",
        "dispatch_mode": "PARALLEL" if len(batch) > 1 else ("SINGLE" if batch else "NONE"),
        "max_parallel": max_parallel,
        "ready_packages": batch,
        "execution_started": False,
        "note": "The MCP server plans only. Kilo Code starts host execution and must submit actual completion evidence.",
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")
