"""Persistent repair-until-pass runtime for host-driven AI development agents.

The host coding agent supplies model reasoning and executes approved host tools.
This runtime owns task state, dependency scheduling, repair cycles and evidence-aware completion.
External permission, transport and approval blockers remain explicit and never become false PASS.
"""
from __future__ import annotations

import json
import os
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import intelligent_system as core
import orchestrator
import adapter_manager
from storage_safety import atomic_write_json

DATA_DIR = Path(os.environ.get("INTELLIGENT_SYSTEM_DATA", core.DATA_DIR)).resolve()
RUNS_DIR = DATA_DIR / "runs"
VALID_ACTION_RESULTS = {"PASS", "FAIL", "NOT VERIFIED"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _safe_run_id(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[a-f0-9-]{8,64}", value):
        raise ValueError("Invalid runtime run ID")
    return value


def _path(run_id: str) -> Path:
    return RUNS_DIR / (_safe_run_id(run_id) + ".json")


def _save(run: dict[str, Any]) -> None:
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    atomic_write_json(_path(run["run_id"]), run)


def get_run(run_id: str) -> dict[str, Any]:
    target = _path(run_id)
    if not target.is_file():
        raise FileNotFoundError("Runtime run not found")
    return json.loads(target.read_text(encoding="utf-8"))


def start_run(task_id: str, agent_id: str, capabilities: list[str] | None = None) -> dict[str, Any]:
    """Start a run from a task and its host-reviewed specialist plan."""
    if not isinstance(agent_id, str) or not agent_id.strip():
        raise ValueError("agent_id is required")
    # Never trust capabilities passed to this tool; use the registered host profile.
    profile = adapter_manager.get_agent(agent_id)
    if (profile.get("status") != "CONNECTED" or profile.get("mcp_connected") is not True
            or not any(isinstance(item, str) and item.strip() for item in profile.get("evidence", []))):
        raise PermissionError("A connected, registered MCP host adapter is required before starting a runtime.")
    verified_capabilities = profile.get("verified_capabilities", [])
    task = core.get_task(task_id)
    execution_plan = orchestrator.build_execution_plan(task)
    if execution_plan["status"] != "READY":
        return execution_plan
    run_id = str(uuid.uuid4())
    actions = []
    for source in execution_plan["actions"]:
        actions.append({**source, "status": "PENDING", "attempts": 0,
                        "last_result": None, "last_summary": "", "evidence": [],
                        "attempt_history": [], "no_progress_detected": False,
                        "started_at": None, "completed_at": None})
    run = {
        "run_id": run_id, "task_id": task_id, "agent_id": agent_id.strip(),
        "capabilities": sorted(set(verified_capabilities)),
        "state": "RUNNING", "created_at": _now(), "updated_at": _now(),
        "current_action": None, "actions": actions,
        "retry_policy": "UNBOUNDED_ACTIONABLE_REPAIR",
        "execution_mode": "HOST_SUBAGENT_HANDOFF" if "subagents" in verified_capabilities else "HOST_AGENT_SEQUENTIAL",
        "limitations": [
            "The connected host agent supplies model reasoning; this MCP runtime does not contain or call a separate LLM.",
            "The host agent executes project filesystem, terminal, browser and native build operations under host permissions.",
            "Subagent execution is used only when the host explicitly exposes and verifies that capability.",
        ],
    }
    _save(run)
    task["state"] = "EXECUTING"
    task["runtime_run_id"] = run_id
    task["updated_at"] = _now()
    core._write_json(core.TASKS_DIR / f"{task_id}.json", task)
    return {"status": "RUNNING", "run": run, "next_action": next_action(run_id)}


def next_action(run_id: str) -> dict[str, Any]:
    """Return the next dependency-ready action, or a truthful wait/completion state."""
    run = get_run(run_id)
    if run["state"] != "RUNNING":
        return {"status": run["state"], "run_id": run_id, "action": None}
    active = next((item for item in run["actions"] if item["status"] == "IN_PROGRESS"), None)
    if active:
        return {"status": "ACTION_IN_PROGRESS", "run_id": run_id, "action": active,
                "instruction": "Finish or report the currently leased action before requesting another action."}
    completed = {item["action_id"] for item in run["actions"] if item["status"] == "COMPLETED"}
    for action in run["actions"]:
        if action["status"] in {"PENDING", "RETRY_PENDING"} and set(action.get("depends_on", [])).issubset(completed):
            action["status"] = "IN_PROGRESS"
            action["started_at"] = action.get("started_at") or _now()
            action["attempts"] += 1
            run["current_action"] = action["action_id"]
            run["updated_at"] = _now()
            _save(run)
            dispatch = {
                "mode": run["execution_mode"],
                "assigned_role": action.get("owner", "AI Agent"),
                "role_id": action.get("role_id"),
                "native_dispatch": "The host agent may invoke its own native subagent API only because this capability was explicitly evidence-verified." if run["execution_mode"] == "HOST_SUBAGENT_HANDOFF" else "No native subagent capability was verified; execute this assignment sequentially through the connected host agent.",
                "required_handoff": ["assigned role", "task-specific responsibilities", "dependency outputs", "acceptance criteria", "actual evidence", "blockers"],
            }
            return {"status": "ACTION_READY", "run_id": run_id, "action": action,
                    "execution_mode": run["execution_mode"], "dispatch": dispatch,
                    "instruction": "The framework schedules and records this assignment. The host agent performs the actual specialist handoff/execution with its approved native tools, then reports observed results and evidence. On every retry, inspect the complete attempt_history, compare prior diagnosis/changes/results, and choose a concrete repair. If no_progress_detected is true, a materially different strategy is mandatory. Rerun the failed action and affected regressions with fresh evidence. Keep the workflow running until COMPLETED or a genuine external blocker is proven."}
    unfinished = [x for x in run["actions"] if x["status"] not in {"COMPLETED", "SKIPPED"}]
    if unfinished:
        return {"status": "WAITING", "run_id": run_id, "blocked_actions": [
            {"action_id": x["action_id"], "status": x["status"], "depends_on": x.get("depends_on", [])}
            for x in unfinished]}
    run["state"] = "AWAITING_GOVERNANCE"
    run["current_action"] = None
    run["updated_at"] = _now()
    _save(run)
    return {"status": "AWAITING_GOVERNANCE", "run_id": run_id,
            "instruction": "Call finalize_runtime_run after task QA and acceptance evidence have been recorded."}


def report_action(run_id: str, action_id: str, status: str, summary: str,
                  evidence: list[str] | None = None, output: dict[str, Any] | None = None) -> dict[str, Any]:
    """Record observed results; actionable FAIL outcomes remain in a persistent repair loop."""
    if status not in VALID_ACTION_RESULTS:
        raise ValueError("status must be PASS, FAIL or NOT VERIFIED")
    if not isinstance(summary, str) or not summary.strip():
        raise ValueError("A non-empty summary is required")
    if evidence is not None and (not isinstance(evidence, list) or not all(isinstance(x, str) and x.strip() for x in evidence)):
        raise ValueError("evidence must be a list of non-empty strings")
    if status == "PASS" and not evidence:
        raise ValueError("A PASS action result requires non-empty execution evidence")
    if output is not None and not isinstance(output, dict):
        raise ValueError("output must be an object")
    run = get_run(run_id)
    if run["state"] != "RUNNING":
        raise ValueError("Runtime run is not accepting action results")
    action = next((x for x in run["actions"] if x["action_id"] == action_id), None)
    if action is None or action["status"] != "IN_PROGRESS" or run.get("current_action") != action_id:
        raise ValueError("Action is unknown or is not the currently leased action")
    action["last_result"] = status
    action["last_summary"] = summary.strip()
    action["evidence"] = [str(x) for x in (evidence or [])]
    action["output"] = output or {}
    action["updated_at"] = _now()
    attempt = {
        "attempt": action.get("attempts", 1),
        "status": status,
        "summary": summary.strip(),
        "evidence": [str(x) for x in (evidence or [])],
        "output": output or {},
        "recorded_at": _now(),
    }
    history = action.setdefault("attempt_history", [])
    previous_failures = [item for item in history if item.get("status") == "FAIL"]
    signature = (summary.strip().casefold(), tuple(str(x).strip().casefold() for x in (evidence or [])))
    repeated_signature = any(
        (item.get("summary", "").strip().casefold(),
         tuple(str(x).strip().casefold() for x in item.get("evidence", []))) == signature
        for item in previous_failures
    )
    action["no_progress_detected"] = bool(status == "FAIL" and repeated_signature)
    history.append(attempt)
    run["current_action"] = None
    if status == "PASS":
        action["status"] = "COMPLETED"
        action["completed_at"] = _now()
        action["retry_guidance"] = None
    elif status == "FAIL":
        action["status"] = "RETRY_PENDING"
        action["retry_guidance"] = (
            "Persistent repair loop: inspect the full attempt_history, diagnose the root cause, make a concrete "
            + ("materially different repair strategy because the same failure signature repeated. " if action["no_progress_detected"] else "repair and record what changed. ")
            + "Then rerun this action and affected regressions with fresh evidence. Continue while the issue is actionable. "
            "If progress is impossible because of denied permission, required human approval, unavailable MCP transport, "
            "provider quota or another external dependency, report NOT VERIFIED with exact evidence."
        )
    else:
        action["status"] = "BLOCKED"
        action["retry_guidance"] = (
            "External or unverifiable blocker. Do not claim readiness or bypass permissions. Record the exact missing "
            "approval, connection, capability or evidence required."
        )
        run["state"] = "BLOCKED"
    run["updated_at"] = _now()
    _save(run)
    return {"status": run["state"], "action": action, "next": next_action(run_id) if run["state"] == "RUNNING" else None}


def runtime_status(run_id: str) -> dict[str, Any]:
    run = get_run(run_id)
    counts = {key: sum(x["status"] == key for x in run["actions"])
              for key in ("PENDING", "IN_PROGRESS", "RETRY_PENDING", "COMPLETED", "BLOCKED")}
    return {"run_id": run_id, "task_id": run["task_id"], "state": run["state"],
            "counts": counts, "current_action": run.get("current_action"),
            "execution_mode": run["execution_mode"], "retry_policy": run.get("retry_policy", "LEGACY_BOUNDED"),
            "updated_at": run["updated_at"]}


def finalize_run(run_id: str) -> dict[str, Any]:
    """Close only when every planned action and task evidence independently pass."""
    run = get_run(run_id)
    if run["state"] not in {"AWAITING_GOVERNANCE", "RUNNING"}:
        return {"status": run["state"], "detail": "Run is blocked, cancelled or already finalized."}
    unfinished = [x["action_id"] for x in run["actions"] if x["status"] != "COMPLETED"]
    if unfinished:
        return {"status": "NOT VERIFIED", "unfinished_actions": unfinished}
    task = core.get_task(run["task_id"])
    import governance
    gate = governance.evaluate_task_evidence(task)
    run["governance"] = gate
    if gate["status"] != "PASS":
        # Re-open the governance action so the host agent can repair missing/failed
        # acceptance or QA evidence and re-enter the same persistent workflow.
        gate_action = next((item for item in run["actions"] if item["action_id"] == "governance-gate"), None)
        if gate_action is not None:
            gate_action["status"] = "RETRY_PENDING"
            gate_action["last_result"] = gate["status"]
            gate_action["last_summary"] = "Governance did not pass; repair the listed evidence gaps and re-run this gate."
            gate_action["retry_guidance"] = "Review governance findings, fix the underlying issue or record missing verified QA/acceptance evidence, then re-run Governance."
            gate_action["completed_at"] = None
            run["state"] = "RUNNING"
            run["current_action"] = None
            run["updated_at"] = _now()
            _save(run)
            task["state"] = "EXECUTING"
            task["completion"] = gate["status"]
            task["updated_at"] = _now()
            core._write_json(core.TASKS_DIR / f"{task['task_id']}.json", task)
            return {"status": "REPAIR_REQUIRED", "run_id": run_id, "governance": gate,
                    "next_action": next_action(run_id),
                    "detail": "Governance gaps are repairable workflow work; the run remains active until evidence-backed PASS or a genuine external blocker."}
        run["state"] = "BLOCKED"
    else:
        run["state"] = "COMPLETED"
    run["updated_at"] = _now()
    _save(run)
    task["state"] = "VERIFIED" if gate["status"] == "PASS" else "NEEDS_FIX"
    task["completion"] = gate["status"]
    task["updated_at"] = _now()
    core._write_json(core.TASKS_DIR / f"{task['task_id']}.json", task)
    return {"status": gate["status"], "run_id": run_id, "governance": gate,
            "detail": "PASS requires every action, acceptance criterion and latest QA result to have evidence-backed PASS."}


def cancel_run(run_id: str, reason: str) -> dict[str, Any]:
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("A cancellation reason is required")
    run = get_run(run_id)
    if run["state"] in {"COMPLETED", "CANCELLED"}:
        return {"status": run["state"], "run_id": run_id}
    run["state"] = "CANCELLED"
    run["cancel_reason"] = reason.strip()
    run["updated_at"] = _now()
    _save(run)
    return {"status": "CANCELLED", "run_id": run_id, "reason": reason.strip()}
