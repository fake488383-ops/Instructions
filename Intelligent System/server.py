"""MCP gateway for Intelligent System with bounded self-healing.

The connected AI agent remains the execution host. This server provides
Engineer Team discovery, scoped dispatch, task tracking, health diagnosis,
and safe in-process recovery. It cannot restart the MCP host or an AI agent.
"""
from __future__ import annotations

import importlib.util
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

from capabilities import register_capability_tools
from Core import (
    agent_monitor, architecture_intelligence, diagnostic_engine, performance_optimizer,
    project_analyzer, safety_policy_engine, task_planner,
)
from Core.agent_monitor import AgentEventMonitor


def _load_governance_module(module_name: str, filename: str) -> Any:
    path = ROOT / "Governance Engine" / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load governance module: {filename}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

ROOT = Path(__file__).resolve().parent
TEAM_ROOT = ROOT / "Engineer Team"
TEAM_CONFIG_PATH = TEAM_ROOT / "TEAM_CONFIG.json"
SYSTEM_CONFIG_PATH = ROOT / "intelligent_system.config.json"

TEAM_CONFIG: dict[str, Any] = {}
SYSTEM_CONFIG: dict[str, Any] = {}
ENGINEERS: list[dict[str, Any]] = []
ROUTING_KEYWORDS: dict[str, list[str]] = {}
VALID_STATUSES: set[str] = set()
TASKS: dict[str, dict[str, Any]] = {}
LAST_RECOVERY: dict[str, Any] = {"status": "NOT_RUN", "actions": []}
AGENT_MONITOR = AgentEventMonitor()
GOVERNANCE_SUPERVISION = _load_governance_module("governance_supervision", "supervision.py")
GOVERNANCE_COMPLIANCE = _load_governance_module("governance_compliance", "compliance_checker.py")
GOVERNANCE_HEALTH = _load_governance_module("governance_health_monitor", "health_monitor.py")
INTELLIGENCE_MODULES = {
    "project_analyzer": project_analyzer, "architecture_intelligence": architecture_intelligence,
    "task_planner": task_planner, "autonomous_orchestrator": __import__("Core.autonomous_orchestrator", fromlist=["*"]),
    "agent_monitor": agent_monitor, "diagnostic_engine": diagnostic_engine,
    "self_healing_engine": __import__("Core.self_healing_engine", fromlist=["*"]),
    "performance_optimizer": performance_optimizer,
    "memory_engine": __import__("Core.memory_engine", fromlist=["*"]),
    "tool_manager": __import__("Core.tool_manager", fromlist=["*"]),
    "verification_engine": __import__("Core.verification_engine", fromlist=["*"]),
    "self_improvement_engine": __import__("Core.self_improvement_engine", fromlist=["*"]),
    "recovery_manager": __import__("Core.recovery_manager", fromlist=["*"]),
    "safety_policy_engine": safety_policy_engine,
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load_runtime_config() -> None:
    """Load and validate config atomically; retain last-known-good state on failure."""
    global TEAM_CONFIG, SYSTEM_CONFIG, ENGINEERS, ROUTING_KEYWORDS, VALID_STATUSES

    with TEAM_CONFIG_PATH.open("r", encoding="utf-8") as handle:
        candidate_team = json.load(handle)
    with SYSTEM_CONFIG_PATH.open("r", encoding="utf-8") as handle:
        candidate_system = json.load(handle)

    candidate_engineers = candidate_team["engineers"]
    candidate_routing = candidate_system["routing_keywords"]
    candidate_statuses = set(candidate_team["statuses"])
    expected_count = candidate_system["team"]["expected_engineer_count"]

    if not isinstance(candidate_engineers, list) or not candidate_engineers:
        raise ValueError("Engineer Team configuration must contain a non-empty engineers list.")
    role_ids = [item["role_id"] for item in candidate_engineers]
    if len(role_ids) != len(set(role_ids)):
        raise ValueError("Engineer Team configuration contains duplicate role IDs.")
    if len(candidate_engineers) != candidate_team["engineer_count"] or len(candidate_engineers) != expected_count:
        raise ValueError("Engineer Team count does not match configured expected count.")
    if not isinstance(candidate_routing, dict):
        raise ValueError("Routing keywords must be a JSON object.")
    unknown_routes = sorted(set(candidate_routing) - set(role_ids))
    if unknown_routes:
        raise ValueError(f"Routing references unknown role IDs: {unknown_routes}")

    # Swap only after every structural validation has passed.
    TEAM_CONFIG = candidate_team
    SYSTEM_CONFIG = candidate_system
    ENGINEERS = candidate_engineers
    ROUTING_KEYWORDS = candidate_routing
    VALID_STATUSES = candidate_statuses


def _safe_reload_runtime_config() -> dict[str, Any]:
    """Attempt a bounded, read-only recovery by reloading valid on-disk config."""
    try:
        _load_runtime_config()
        return {"status": "RECOVERED", "action": "Reloaded and validated runtime configuration."}
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        return {
            "status": "FAILED",
            "action": "Configuration reload was attempted; last-known-good in-memory state was preserved.",
            "error": f"{type(exc).__name__}: {exc}",
        }


def _find_engineer(role_id: str) -> dict[str, Any] | None:
    return next((item for item in ENGINEERS if item["role_id"] == role_id), None)


def _engineer_folder(engineer: dict[str, Any]) -> Path:
    folder = TEAM_ROOT / f'{engineer["sequence"]:02d} - {engineer["name"]}'
    resolved = folder.resolve()
    if TEAM_ROOT.resolve() not in resolved.parents:
        raise ValueError("Engineer folder path is outside Engineer Team.")
    return resolved


def _read_engineer_instructions(engineer: dict[str, Any]) -> str:
    path = _engineer_folder(engineer) / "ENGINEER.md"
    if not path.is_file():
        raise FileNotFoundError(f"Missing engineer instructions: {path.name}")
    return path.read_text(encoding="utf-8")


def _select_engineers(task: str, requested: list[str] | None) -> list[dict[str, Any]]:
    if requested:
        selected: list[dict[str, Any]] = []
        for role_id in requested:
            engineer = _find_engineer(role_id)
            if engineer is None:
                raise ValueError(f"Unknown engineer role_id: {role_id}")
            if engineer not in selected:
                selected.append(engineer)
        return selected

    text = task.casefold()
    scores: list[tuple[int, int, dict[str, Any]]] = []
    for engineer in ENGINEERS:
        keywords = ROUTING_KEYWORDS.get(engineer["role_id"], [])
        score = sum(1 for word in keywords if word.casefold() in text)
        if score:
            scores.append((score, -engineer["sequence"], engineer))

    scores.sort(reverse=True, key=lambda item: (item[0], item[1]))
    if not scores:
        fallback = _find_engineer(SYSTEM_CONFIG["routing"]["no_match_fallback_role_id"])
        return [fallback] if fallback else []
    limit = int(SYSTEM_CONFIG["routing"]["max_automatic_engineers"])
    return [entry[2] for entry in scores[:limit]]


def _health_check() -> dict[str, Any]:
    missing_files: list[str] = []
    invalid_folders: list[str] = []
    for engineer in ENGINEERS:
        try:
            expected = _engineer_folder(engineer) / "ENGINEER.md"
            if not expected.is_file():
                missing_files.append(str(expected.relative_to(ROOT)))
        except (KeyError, OSError, ValueError) as exc:
            invalid_folders.append(f'{engineer.get("name", "unknown")}: {exc}')

    role_ids = [item["role_id"] for item in ENGINEERS]
    duplicate_role_ids = sorted({role for role in role_ids if role_ids.count(role) > 1})
    unknown_routing_roles = sorted(set(ROUTING_KEYWORDS) - set(role_ids))
    expected_count = SYSTEM_CONFIG.get("team", {}).get("expected_engineer_count")
    count_ok = len(ENGINEERS) == TEAM_CONFIG.get("engineer_count") == expected_count
    ok = count_ok and not missing_files and not invalid_folders and not duplicate_role_ids and not unknown_routing_roles
    return {
        "status": "READY" if ok else "DEGRADED",
        "team_size": len(ENGINEERS),
        "configured_team_size": TEAM_CONFIG.get("engineer_count"),
        "expected_team_size": expected_count,
        "missing_engineer_files": missing_files,
        "invalid_engineer_folders": invalid_folders,
        "duplicate_role_ids": duplicate_role_ids,
        "unknown_routing_role_ids": unknown_routing_roles,
        "mcp_host_connection": "NOT_VERIFIABLE_FROM_SERVER_SIDE",
        "note": "READY covers local configuration and Engineer files only; the MCP host must verify the live handshake and tool discovery.",
    }


def _apply_reload_health(health: dict[str, Any], recovery: dict[str, Any]) -> dict[str, Any]:
    """Do not report READY when the authoritative on-disk config could not be reloaded."""
    result = dict(health)
    if recovery.get("status") != "RECOVERED":
        result["status"] = "DEGRADED"
        result["configuration_reload_error"] = recovery.get("error", "Configuration reload did not complete.")
    return result


def _ensure_runtime_ready() -> None:
    """Reload and validate local state before core operations; fail safely if degraded."""
    recovery = _safe_reload_runtime_config()
    health = _apply_reload_health(_health_check(), recovery)
    if health["status"] != "READY":
        raise RuntimeError(
            "Intelligent System is not ready after one safe recovery attempt. "
            f"Health={health}; recovery={recovery}"
        )


_load_runtime_config()

mcp = FastMCP(
    SYSTEM_CONFIG["mcp"]["server_name"],
    instructions=(
        "You are the Intelligent System gateway. Route work through the "
        "configured Engineer Team. Diagnose local health issues and use only "
        "bounded, read-only self-recovery. The connected AI agent executes "
        "project work; never claim that engineers ran independently."
    ),
)


@mcp.tool()
def intelligence_modules_status() -> dict[str, Any]:
    """Report importable Core modules; this is not a substitute for their unit/runtime tests."""
    return {"module_count": len(INTELLIGENCE_MODULES),
            "modules": [{"name": name, "loaded": module is not None} for name, module in INTELLIGENCE_MODULES.items()],
            "status": "MODULES_IMPORTED" if len(INTELLIGENCE_MODULES) == 14 else "MODULE_SET_INCOMPLETE",
            "verification": "IMPORT_CHECK_ONLY"}


@mcp.tool()
def record_agent_activity(task_id: str, event_type: str, detail: str, source: str = "connected_agent_host") -> dict[str, Any]:
    """Record an explicit activity event reported by the connected AI agent host."""
    if task_id not in TASKS:
        raise ValueError("Unknown task_id. Dispatch the task in this server session first.")
    return AGENT_MONITOR.record(task_id, event_type, detail, source)


@mcp.tool()
def get_agent_activity(task_id: str, limit: int = 100) -> dict[str, Any]:
    """Retrieve explicit host-reported events; no background IDE visibility is implied."""
    if task_id not in TASKS:
        raise ValueError("Unknown task_id in this server session.")
    result = AGENT_MONITOR.list_for_task(task_id, limit)
    result["health_summary"] = GOVERNANCE_HEALTH.summarize_events(result["events"])
    return result


@mcp.tool()
def governance_review_task(task_id: str, check_records: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Review task lifecycle and supplied evidence without claiming independent test execution."""
    task = TASKS.get(task_id)
    if task is None:
        raise ValueError("Unknown task_id in this server session.")
    supervision = GOVERNANCE_SUPERVISION.review_task(task)
    compliance = GOVERNANCE_COMPLIANCE.review_compliance(task, check_records)
    return {"task_id": task_id, "supervision": supervision, "compliance": compliance,
            "decision": "COMPLIANT_FOR_REVIEW" if supervision["decision"] == "ACCEPTED_FOR_REVIEW" and compliance["status"] == "COMPLIANT_FOR_REVIEW" else "FOLLOW_UP_REQUIRED",
            "limitations": ["Reported evidence is not independently authenticated.", "IDE Terminal, Problems and Debug Console are not visible unless the host explicitly supplies evidence."]}


@mcp.tool()
def run_architecture_review(project_root: str, max_entries: int = 500) -> dict[str, Any]:
    """Run read-only project path inspection and basic architecture heuristics."""
    inventory = project_analyzer.inspect_project(project_root, max_entries)
    assessment = architecture_intelligence.assess_layout(inventory["entries"])
    return {"inventory": inventory, "assessment": assessment}


@mcp.tool()
def create_dependency_plan(subtasks: list[dict[str, Any]]) -> dict[str, Any]:
    """Validate and order a dependency-aware task plan."""
    return task_planner.build_plan(subtasks)


@mcp.tool()
def classify_reported_failure(message: str) -> dict[str, Any]:
    """Classify supplied failure text; root cause still requires Engineer confirmation."""
    return diagnostic_engine.classify_failure(message)


@mcp.tool()
def compare_reported_benchmarks(before: dict[str, float], after: dict[str, float]) -> dict[str, Any]:
    """Compare caller-supplied benchmark values; this tool does not run benchmarks."""
    return performance_optimizer.compare_benchmarks(before, after)


@mcp.tool()
def evaluate_action_policy(action: str, explicit_approval: bool = False) -> dict[str, Any]:
    """Evaluate conservative risk flags; the connected host must enforce actual permissions."""
    return safety_policy_engine.evaluate_action(action, explicit_approval)


@mcp.tool()
def system_status() -> dict[str, Any]:
    """Check local gateway configuration and Engineer Team readiness."""
    recovery = _safe_reload_runtime_config()
    health = _apply_reload_health(_health_check(), recovery)
    return {
        "system": SYSTEM_CONFIG["system_name"],
        **health,
        "transport": "MCP stdio",
        "task_tracking": "in-memory for this server session",
        "independent_engineer_runtimes": False,
        "last_config_recovery": recovery,
    }


@mcp.tool()
def run_self_check() -> dict[str, Any]:
    """Validate configuration, role IDs, routing references, and Engineer files."""
    recovery = _safe_reload_runtime_config()
    health = _apply_reload_health(_health_check(), recovery)
    return {"health": health, "config_reload_recovery": recovery}


@mcp.tool()
def diagnose_system() -> dict[str, Any]:
    """Diagnose local configuration and Engineer Team issues without modifying files."""
    recovery = _safe_reload_runtime_config()
    health = _apply_reload_health(_health_check(), recovery)
    issues: list[dict[str, str]] = []
    if recovery.get("status") != "RECOVERED":
        issues.append({"area": "configuration_reload", "problem": "The authoritative on-disk configuration could not be reloaded; last-known-good memory state was retained.", "suggested_action": "Check JSON syntax, file access, and restore the valid configuration from the trusted source."})
    if health["status"] != "READY":
        if health["missing_engineer_files"]:
            issues.append({"area": "engineer_instructions", "problem": "One or more ENGINEER.md files are missing.", "suggested_action": "Restore the missing instruction file from the trusted repository."})
        if health["invalid_engineer_folders"]:
            issues.append({"area": "engineer_paths", "problem": "One or more Engineer folder paths are invalid.", "suggested_action": "Correct the folder name/path in the trusted configuration after review."})
        if health["duplicate_role_ids"] or health["unknown_routing_role_ids"] or health["team_size"] != health["expected_team_size"]:
            issues.append({"area": "team_configuration", "problem": "Engineer Team IDs, routing references, or configured count are inconsistent.", "suggested_action": "Correct the authoritative TEAM_CONFIG.json and routing configuration, then rerun self-check."})
    return {
        "diagnosis": "NO_LOCAL_CONFIGURATION_ISSUES" if not issues else "ISSUES_FOUND",
        "health": health,
        "recovery_attempt": recovery,
        "issues": issues,
        "host_connection": "Cannot be diagnosed from inside an MCP stdio server; verify from the AI agent host by checking connection, tool discovery, and successful tool calls.",
    }


@mcp.tool()
def recover_system() -> dict[str, Any]:
    """Attempt safe in-process recovery; never edits files, restarts the host, or changes permissions."""
    global LAST_RECOVERY
    actions = [_safe_reload_runtime_config()]
    health = _health_check()
    if health["status"] == "READY" and actions[0]["status"] == "RECOVERED":
        result = {
            "status": "RECOVERED_OR_HEALTHY",
            "actions": actions,
            "health": health,
            "scope": "Reloaded and validated local runtime configuration and Engineer instruction paths.",
            "limitations": [
                "No project files or configuration files were modified.",
                "This tool cannot restart a stopped MCP process or reconnect a disconnected AI agent.",
                "The AI agent host must perform and verify host-side reconnection and tool discovery.",
            ],
        }
    elif health["status"] == "READY":
        result = {
            "status": "DEGRADED_USING_LAST_KNOWN_GOOD",
            "actions": actions,
            "health": health,
            "next_step": "Runtime is using its last-known-good in-memory configuration, but the authoritative on-disk configuration could not be reloaded. Restore/fix it and retry.",
        }
    else:
        result = {
            "status": "BLOCKED",
            "actions": actions,
            "health": health,
            "scope": "Safe in-process recovery only.",
            "next_step": "Restore or correct the reported source configuration/instruction files, then retry. No destructive automatic edits were made.",
        }
    LAST_RECOVERY = {"status": result["status"], "actions": actions, "at": _utc_now()}
    return result


@mcp.tool()
def list_engineers() -> list[dict[str, Any]]:
    """List all configured Engineers, role IDs, domains, and boundaries."""
    _ensure_runtime_ready()
    return [
        {
            "sequence": item["sequence"],
            "name": item["name"],
            "role_id": item["role_id"],
            "domain": item["domain"],
            "boundary": item["boundary"],
        }
        for item in ENGINEERS
    ]


@mcp.tool()
def get_engineer_instructions(role_id: str) -> dict[str, str]:
    """Read the authoritative ENGINEER.md for one role_id."""
    _ensure_runtime_ready()
    engineer = _find_engineer(role_id)
    if engineer is None:
        raise ValueError(f"Unknown engineer role_id: {role_id}")
    return {
        "engineer": engineer["name"],
        "role_id": role_id,
        "instructions": _read_engineer_instructions(engineer),
    }


@mcp.tool()
def dispatch_task(
    task_description: str,
    acceptance_criteria: list[str] | None = None,
    requested_engineers: list[str] | None = None,
    allowed_paths: list[str] | None = None,
    out_of_scope: list[str] | None = None,
    dependencies: list[str] | None = None,
    required_evidence: list[str] | None = None,
) -> dict[str, Any]:
    """Create a scoped task packet and route it to relevant Engineer Team roles."""
    _ensure_runtime_ready()
    if not task_description.strip():
        raise ValueError("task_description must not be empty.")

    selected = _select_engineers(task_description, requested_engineers)
    if not selected:
        raise RuntimeError("No engineers are configured.")

    task_id = f"IS-{uuid.uuid4().hex[:12].upper()}"
    criteria = acceptance_criteria or ["Complete the requested outcome within the assigned domain."]
    evidence = required_evidence or ["Changed paths", "Checks actually run", "Observed results and limitations"]
    assignments = []

    for index, engineer in enumerate(selected):
        instructions = _read_engineer_instructions(engineer)
        assignments.append({
            "engineer": engineer["name"],
            "role_id": engineer["role_id"],
            "accountability": "PRIMARY" if index == 0 else "SUPPORTING",
            "scope": engineer["domain"],
            "out_of_scope": out_of_scope or [engineer["boundary"]],
            "allowed_paths": allowed_paths or ["Project paths relevant to this task, subject to project instructions and domain ownership."],
            "dependencies": dependencies or [],
            "acceptance_criteria": criteria,
            "required_evidence": evidence,
            "handoff_target": engineer["handoff"],
            "engineer_instructions": instructions,
        })

    packet = {
        "task_id": task_id,
        "status": "DISPATCHED",
        "created_at": _utc_now(),
        "task_description": task_description,
        "primary_engineer": selected[0]["name"],
        "selected_engineers": [item["name"] for item in selected],
        "assignments": assignments,
        "execution_owner": "Connected AI agent",
        "execution_note": "The connected AI agent must carry out the assignments, respect project permissions, and report actual evidence.",
    }
    TASKS[task_id] = {
        "task_id": task_id,
        "status": "DISPATCHED",
        "created_at": packet["created_at"],
        "task_description": task_description,
        "selected_engineers": packet["selected_engineers"],
        "reports": [],
    }
    return packet


@mcp.tool()
def report_task_result(
    task_id: str,
    status: str,
    summary: str,
    evidence: list[str] | None = None,
    changed_paths: list[str] | None = None,
    next_handoff: str | None = None,
) -> dict[str, Any]:
    """Record the connected agent's actual result for a dispatched task."""
    task = TASKS.get(task_id)
    if task is None:
        raise ValueError("Unknown task_id. Dispatch the task in this server session first.")
    normalized = status.strip().upper()
    if normalized not in VALID_STATUSES:
        raise ValueError(f"status must be one of: {', '.join(sorted(VALID_STATUSES))}")
    report = {
        "reported_at": _utc_now(),
        "status": normalized,
        "summary": summary,
        "evidence": evidence or [],
        "changed_paths": changed_paths or [],
        "next_handoff": next_handoff,
        "reported_by": "Connected AI agent",
    }
    task["reports"].append(report)
    task["status"] = normalized
    return {"task_id": task_id, "recorded": True, "latest_report": report}


@mcp.tool()
def get_task_status(task_id: str) -> dict[str, Any]:
    """Get the latest status and reports for a task in this server session."""
    task = TASKS.get(task_id)
    if task is None:
        raise ValueError("Unknown task_id in this server session.")
    return task


register_capability_tools(mcp)


if __name__ == "__main__":
    mcp.run(transport="stdio")
