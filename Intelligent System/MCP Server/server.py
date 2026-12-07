"""Agentix shared MCP service: Engineer registry and evidence-backed task ledger.

The server intentionally does not spawn agents, run shell commands, or edit product
source. Native subagent dispatch and product execution remain host responsibilities.
"""
from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

SERVER_DIR = Path(__file__).resolve().parent
FRAMEWORK_ROOT = Path(os.environ.get("AGENTIX_FRAMEWORK_ROOT", SERVER_DIR.parent)).expanduser().resolve()
PROJECT_ROOT = FRAMEWORK_ROOT.parent
ENGINEERS_ROOT = PROJECT_ROOT / "Development Engineers"
if str(ENGINEERS_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINEERS_ROOT))
from capability_registry import validate_registry

GOVERNANCE_ROOT = FRAMEWORK_ROOT / "Governance Engine"
if str(GOVERNANCE_ROOT) not in sys.path:
    sys.path.insert(0, str(GOVERNANCE_ROOT))
from governance_controller import evaluate_completion

INTELLIGENCE_ROOT = FRAMEWORK_ROOT / "Intelligence Engine"
EXECUTION_ROOT = FRAMEWORK_ROOT / "Execution Engine"
TESTING_ROOT = FRAMEWORK_ROOT / "Testing Engine"
KNOWLEDGE_ROOT = FRAMEWORK_ROOT / "Memory & Knowledge Engine"
KNOWLEDGE_STORE_FILE = SERVER_DIR / ".runtime" / "knowledge_store.json"
if str(INTELLIGENCE_ROOT) not in sys.path:
    sys.path.insert(0, str(INTELLIGENCE_ROOT))
if str(EXECUTION_ROOT) not in sys.path:
    sys.path.insert(0, str(EXECUTION_ROOT))
if str(TESTING_ROOT) not in sys.path:
    sys.path.insert(0, str(TESTING_ROOT))
if str(KNOWLEDGE_ROOT) not in sys.path:
    sys.path.insert(0, str(KNOWLEDGE_ROOT))
from knowledge_store import remember_fact, search_facts
from orchestrator import build_orchestration_plan
from execution_contract import build_execution_contract
from quality_plan import build_quality_plan

STATE_DIR = SERVER_DIR / ".runtime"
STATE_FILE = STATE_DIR / "task_ledger.json"
LOCK_FILE = STATE_DIR / "task_ledger.lock"
VALID_STATES = {"PASS", "FAIL", "PARTIAL", "BLOCKED", "NOT RUN", "NOT VERIFIED", "NOT APPLICABLE"}
VALID_CHECKS = {"build", "tests", "manual_qa", "automated_qa", "runtime", "security", "acceptance"}

mcp = FastMCP("Agentix Autonomous Development System")


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _roles() -> list[dict[str, Any]]:
    roles = []
    if not ENGINEERS_ROOT.is_dir():
        return roles
    for folder in sorted(ENGINEERS_ROOT.iterdir()):
        charter = folder / "ENGINEER.md"
        profile_path = folder / "CAPABILITY_PROFILE.json"
        if not folder.is_dir() or not charter.is_file() or not profile_path.is_file():
            continue
        try:
            profile = json.loads(profile_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        roles.append({
            "folder_name": folder.name,
            "name": profile.get("display_name", folder.name),
            "profile": profile,
            "charter_path": str(charter),
            "profile_path": str(profile_path),
        })
    return roles


def _resolve_engineer(name: str) -> dict[str, Any] | None:
    folded = name.casefold().strip()
    return next((r for r in _roles()
                 if r["name"].casefold() == folded or r["folder_name"].casefold() == folded), None)


@contextmanager
def _ledger_lock():
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with LOCK_FILE.open("a+b") as handle:
        handle.seek(0, os.SEEK_END)
        if handle.tell() == 0:
            handle.write(b"0")
            handle.flush()
        handle.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            handle.seek(0)
            if os.name == "nt":
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _read_ledger() -> dict[str, Any]:
    if not STATE_FILE.is_file():
        return {"schema_version": 1, "tasks": {}}
    try:
        data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        if data.get("schema_version") != 1 or not isinstance(data.get("tasks"), dict):
            raise ValueError("Unsupported task ledger schema")
        return data
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Task ledger cannot be read safely: {exc}") from exc


def _write_ledger(data: dict[str, Any]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=STATE_DIR,
                                     prefix="ledger-", suffix=".tmp", delete=False) as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
        temporary = Path(stream.name)
    os.replace(temporary, STATE_FILE)


def _mutate(mutator):
    with _ledger_lock():
        ledger = _read_ledger()
        result = mutator(ledger)
        _write_ledger(ledger)
        return result


@mcp.tool()
def framework_status() -> dict[str, Any]:
    """Check the local framework package and canonical 14-Engineer roster."""
    roles = _roles()
    registry = validate_registry(ENGINEERS_ROOT, expected_count=14)
    missing = []
    for required in ("AGENT_ROADMAP_AUTOMATION.md", "Engineers Teams/README.md",
                     "Governance Engine/README.md", "Governance Engine/governance_controller.py",
                     "Agent Adapters/README.md", "Intelligence Engine/planner.py",
                     "Execution Engine/execution_contract.py", "Testing Engine/quality_plan.py",
                     "Memory & Knowledge Engine/knowledge_policy.json",
                     "Memory & Knowledge Engine/knowledge_store.py",
                     "Agent Adapters/agentix_cli.py"):
        if not (FRAMEWORK_ROOT / required).is_file():
            missing.append(required)
    for required in ("Development Engineers/README.md", "Development Engineers/ORCHESTRATION_CONTRACT.md",
                     "Development Engineers/orchestrator.py", "Development Engineers/capability_registry.py"):
        if not (PROJECT_ROOT / required).is_file():
            missing.append(required)
    if not (PROJECT_ROOT / "AGENTS.md").is_file():
        missing.append("../AGENTS.md (project-root entry point)")
    return {
        "framework_root": str(FRAMEWORK_ROOT),
        "engineer_count": len(roles),
        "expected_engineer_count": 14,
        "engineers": [r["name"] for r in roles],
        "missing_framework_files": missing,
        "registry_validation": registry,
        "status": "PASS" if len(roles) == 14 and registry["passed"] and not missing else "FAIL",
        "native_subagent_dispatch": "HOST-DEPENDENT; MCP connectivity does not prove independent subagent support",
        "provider_dispatch": "NOT VERIFIED; inspect host-native capabilities before claiming independent Engineer sessions",
        "development_core": {
            "intelligence_planning": "AVAILABLE; deterministic profile-based planning, Agent review required",
            "execution_contract": "AVAILABLE; host Agent executes work, MCP does not run arbitrary commands",
            "quality_planning": "AVAILABLE; plans evidence gates, does not run tests",
            "knowledge_policy": "AVAILABLE; evidence-backed persistent lexical retrieval; semantic embeddings are not implemented",
        },
    }


@mcp.tool()
def list_engineers() -> dict[str, Any]:
    """List all valid Engineer profiles in the framework."""
    registry = validate_registry(ENGINEERS_ROOT, expected_count=14)
    roles = _roles()
    return {
        "count": len(roles),
        "expected_count": 14,
        "status": "PASS" if registry["passed"] else "FAIL",
        "registry_validation": registry,
        "engineers": [{"name": r["name"], "folder": r["folder_name"],
                       "domain_summary": r["profile"].get("domain_summary", "")} for r in roles],
    }


@mcp.tool()
def get_engineer_profile(engineer_name: str) -> dict[str, Any]:
    """Read one Engineer's complete charter and capability profile."""
    role = _resolve_engineer(engineer_name)
    if role is None:
        return {"status": "NOT FOUND", "engineer": engineer_name}
    return {"status": "PASS", "engineer": role["name"],
            "charter": Path(role["charter_path"]).read_text(encoding="utf-8"),
            "capability_profile": role["profile"]}


@mcp.tool()
def assess_task(task_description: str) -> dict[str, Any]:
    """Score all 14 Engineer profiles against a task and suggest relevant owners."""
    terms = set(re.findall(r"[a-z0-9+#./-]+", task_description.casefold()))
    ranked = []
    roles = _roles()
    for role in roles:
        profile = role["profile"]
        keywords = profile.get("task_keywords", []) + profile.get("capabilities", [])
        matched = sorted({str(item).casefold() for item in keywords
                          if set(re.findall(r"[a-z0-9+#./-]+", str(item).casefold())) & terms})
        score = len(matched)
        if score:
            ranked.append({"engineer": role["name"], "score": score, "matched_terms": matched})
    ranked.sort(key=lambda item: (-item["score"], item["engineer"]))
    registry = validate_registry(ENGINEERS_ROOT, expected_count=14)
    return {
        "assessed_profiles": len(roles),
        "suggested_engineers": ranked if registry["passed"] else [],
        "method": "keyword/profile overlap; active AI Agent must read full charters and make the final scope decision",
        "registry_validation": registry,
        "status": "PASS" if registry["passed"] and len(roles) == 14 else "FAIL",
    }


@mcp.tool()
def start_task(task_title: str, task_description: str, selected_engineers: list[str],
               requires_build: bool = False, requires_tests: bool = True,
               requires_runtime: bool = False) -> dict[str, Any]:
    """Create a shared task record only with the mandatory ordered Architecture and QA pipeline."""
    if not task_title.strip() or not task_description.strip():
        return {"status": "FAIL", "reason": "Task title and description are required."}
    if not selected_engineers:
        return {"status": "FAIL", "reason": "Select at least one relevant Engineer after task assessment."}
    required_sequence = ["Architecture Engineer", "QA Testing Engineer", "QA Automation Engineer"]
    if (len(selected_engineers) < 3
            or selected_engineers[0] != required_sequence[0]
            or selected_engineers[-2:] != required_sequence[1:]):
        return {
            "status": "FAIL",
            "reason": "Use prepare_development_task so the ordered Architecture, relevant domain, QA Testing and QA Automation workflow is prepared.",
        }
    if not requires_tests:
        return {"status": "FAIL", "reason": "The framework baseline test gate cannot be disabled."}
    resolved = []
    for name in selected_engineers:
        role = _resolve_engineer(name)
        if role is None:
            return {"status": "FAIL", "reason": f"Unknown Engineer: {name}"}
        if role["name"] not in resolved:
            resolved.append(role["name"])
    task_id = uuid.uuid4().hex
    task = {
        "task_id": task_id, "title": task_title.strip(), "description": task_description.strip(),
        "status": "IN_PROGRESS", "created_at": _now(), "updated_at": _now(),
        "selected_engineers": resolved,
        "engineer_handoffs": {},
        "required_gates": {
            "build": bool(requires_build),
            "tests": True,
            "manual_qa": True,
            "automated_qa": True,
            "acceptance": True,
            "runtime": bool(requires_runtime),
        },
        "verifications": {},
        "defects": [],
        "unresolved_blockers": [],
        "final_summary": None,
    }
    def save(ledger):
        ledger["tasks"][task_id] = task
        return {"status": "PASS", "task_id": task_id, "selected_engineers": resolved,
                "required_gates": task["required_gates"]}
    return _mutate(save)


@mcp.tool()
def record_engineer_handoff(task_id: str, engineer_name: str, status: str,
                            summary: str, evidence: str, session_id: str = "",
                            execution_mode: str = "native_subagent") -> dict[str, Any]:
    """Record a selected Engineer's handoff; PASS requires a real provider-issued session ID when an independent host session was used, plus an evidence reference."""
    state = status.upper()
    if state not in VALID_STATES:
        return {"status": "FAIL", "reason": f"Allowed states: {sorted(VALID_STATES)}"}
    mode = execution_mode.casefold().strip()
    if mode not in {"native_subagent", "same_session"}:
        return {"status": "FAIL", "reason": "execution_mode must be native_subagent or same_session."}
    if state == "PASS" and (not evidence.strip() or not summary.strip()
                            or (mode == "native_subagent" and not session_id.strip())):
        return {
            "status": "FAIL",
            "reason": "PASS requires a concise summary and evidence; native_subagent additionally requires a real provider-issued session_id. Do not invent session IDs.",
        }
    def save(ledger):
        task = ledger["tasks"].get(task_id)
        if not task:
            return {"status": "NOT FOUND", "task_id": task_id}
        role = _resolve_engineer(engineer_name)
        if not role or role["name"] not in task["selected_engineers"]:
            return {"status": "FAIL", "reason": "Engineer is not assigned to this task."}
        if state == "PASS":
            sequence = task["selected_engineers"]
            current_index = sequence.index(role["name"])
            incomplete_predecessors = [
                name for name in sequence[:current_index]
                if task["engineer_handoffs"].get(name, {}).get("status") != "PASS"
            ]
            if incomplete_predecessors:
                return {
                    "status": "BLOCKED",
                    "reason": "Sequential orchestration requires every preceding Engineer handoff to PASS first.",
                    "pending_predecessors": incomplete_predecessors,
                }
        task["engineer_handoffs"][role["name"]] = {
            "status": state,
            "summary": summary,
            "evidence": evidence,
            "session_id": session_id.strip() or None,
            "execution_mode": mode,
            "recorded_at": _now(),
        }
        task["updated_at"] = _now()
        return {"status": "RECORDED", "task_id": task_id, "engineer": role["name"], "handoff_status": state}
    return _mutate(save)


@mcp.tool()
def record_verification(task_id: str, check_type: str, status: str,
                        summary: str, evidence: str) -> dict[str, Any]:
    """Record actual build, test, runtime, security, or acceptance verification results."""
    check, state = check_type.casefold(), status.upper()
    if check not in VALID_CHECKS or state not in VALID_STATES:
        return {"status": "FAIL", "reason": "Invalid check type or status."}
    if state == "PASS" and (not evidence.strip() or not summary.strip()):
        return {"status": "FAIL", "reason": "PASS verification requires a concise result summary and evidence reference."}
    if state == "NOT APPLICABLE" and not summary.strip():
        return {"status": "FAIL", "reason": "NOT APPLICABLE requires a concise reason."}
    def save(ledger):
        task = ledger["tasks"].get(task_id)
        if not task:
            return {"status": "NOT FOUND", "task_id": task_id}
        task["verifications"][check] = {"status": state, "summary": summary,
                                        "evidence": evidence, "recorded_at": _now()}
        task["updated_at"] = _now()
        return {"status": "RECORDED", "task_id": task_id, "check": check, "verification_status": state}
    return _mutate(save)


@mcp.tool()
def record_defect(
    task_id: str,
    defect_id: str,
    owner_engineer: str,
    severity: str,
    summary: str,
    status: str = "OPEN",
    fix_evidence: str = "",
    manual_retest_evidence: str = "",
    automated_retest_evidence: str = "",
) -> dict[str, Any]:
    """Track a domain-owned defect; RESOLVED requires fix and both QA retest evidence references."""
    severity_value = severity.upper()
    state = status.upper()
    if not defect_id.strip() or not summary.strip():
        return {"status": "FAIL", "reason": "Defect ID and summary are required."}
    if severity_value not in {"CRITICAL", "HIGH", "MEDIUM", "LOW"}:
        return {"status": "FAIL", "reason": "Invalid defect severity."}
    if state not in {"OPEN", "RESOLVED"}:
        return {"status": "FAIL", "reason": "Defect status must be OPEN or RESOLVED."}
    if state == "RESOLVED" and not all(
        value.strip() for value in (fix_evidence, manual_retest_evidence, automated_retest_evidence)
    ):
        return {
            "status": "FAIL",
            "reason": "RESOLVED requires fix, independent manual retest and automated retest evidence references.",
        }

    def save(ledger):
        task = ledger["tasks"].get(task_id)
        if not task:
            return {"status": "NOT FOUND", "task_id": task_id}
        role = _resolve_engineer(owner_engineer)
        if not role or role["name"] not in task["selected_engineers"]:
            return {"status": "FAIL", "reason": "Defect owner must be a selected canonical Engineer."}
        records = task.setdefault("defects", [])
        existing = next((item for item in records if item.get("defect_id") == defect_id), None)
        record = {
            "defect_id": defect_id.strip(),
            "owner_engineer": role["name"],
            "severity": severity_value,
            "summary": summary.strip(),
            "status": state,
            "fix_evidence": fix_evidence.strip(),
            "manual_retest_evidence": manual_retest_evidence.strip(),
            "automated_retest_evidence": automated_retest_evidence.strip(),
            "updated_at": _now(),
        }
        if existing is None:
            records.append(record)
        else:
            existing.update(record)
        task["updated_at"] = _now()
        return {"status": "RECORDED", "task_id": task_id, "defect": record}
    return _mutate(save)


@mcp.tool()
def get_task_status(task_id: str) -> dict[str, Any]:
    """Retrieve the shared task ledger record and outstanding completion gates."""
    with _ledger_lock():
        task = _read_ledger()["tasks"].get(task_id)
    if not task:
        return {"status": "NOT FOUND", "task_id": task_id}
    missing_handoffs = [name for name in task["selected_engineers"]
                        if task["engineer_handoffs"].get(name, {}).get("status") != "PASS"]
    missing_gates = [name for name, required in task["required_gates"].items()
                     if required and task["verifications"].get(name, {}).get("status") not in ("PASS", "NOT APPLICABLE")]
    open_defects = [
        item for item in task.get("defects", [])
        if str(item.get("status", "OPEN")).upper() != "RESOLVED"
    ]
    return {
        "task": task,
        "outstanding_engineer_handoffs": missing_handoffs,
        "outstanding_required_gates": missing_gates,
        "outstanding_defects": open_defects,
    }


@mcp.tool()
def close_task(task_id: str, acceptance_met: bool, acceptance_evidence: str,
               final_summary: str) -> dict[str, Any]:
    """Close only when the executable Governance controller verifies every required condition."""
    def save(ledger):
        task = ledger["tasks"].get(task_id)
        if not task:
            return {"status": "NOT FOUND", "task_id": task_id}
        evaluation = evaluate_completion(
            task,
            acceptance_met=acceptance_met,
            acceptance_evidence=acceptance_evidence,
            final_summary=final_summary,
        )
        task["governance_evaluation"] = evaluation
        task["updated_at"] = _now()
        if evaluation["status"] != "PASS":
            task["status"] = "BLOCKED"
            return {
                "status": "BLOCKED",
                "reason": "Governance completion gate rejected the task.",
                "governance": evaluation,
            }
        task["status"] = "COMPLETE"
        task["final_summary"] = final_summary.strip()
        task["closed_at"] = _now()
        task["updated_at"] = _now()
        return {
            "status": "COMPLETE",
            "task_id": task_id,
            "summary": task["final_summary"],
            "governance": evaluation,
        }
    return _mutate(save)



@mcp.tool()
def plan_development(task_description: str, requires_build: bool = False,
                     requires_runtime: bool = False) -> dict[str, Any]:
    """Create an evidence-oriented development plan from the canonical Engineer profiles."""
    return build_orchestration_plan(
        task_description, _roles(),
        requires_build=requires_build,
        requires_runtime=requires_runtime,
    )


@mcp.tool()
def prepare_development_task(task_title: str, task_description: str,
                             requires_build: bool = False,
                             requires_runtime: bool = False,
                             native_subagents_verified: bool = False) -> dict[str, Any]:
    """Plan a task, create its ledger record and return execution plus quality contracts."""
    plan = build_orchestration_plan(
        task_description, _roles(),
        requires_build=requires_build,
        requires_runtime=requires_runtime,
    )
    if not plan.get("ranked_engineers"):
        return {
            "status": "NEEDS_AGENT_REVIEW",
            "plan": plan,
            "reason": "No canonical Engineer profile matched. The active Agent must inspect all relevant charters and select valid owners before starting the task.",
        }
    started = start_task(
        task_title,
        task_description,
        plan["selected_engineers"],
        requires_build=requires_build,
        requires_tests=True,
        requires_runtime=requires_runtime,
    )
    if started.get("status") != "PASS":
        return {"status": started.get("status", "FAIL"), "plan": plan, "task_creation": started}
    return {
        "status": "READY_FOR_AGENT_REVIEW",
        "task": started,
        "plan": plan,
        "execution_contract": build_execution_contract(
            plan, {"native_subagents": bool(native_subagents_verified)}
        ),
        "quality_plan": build_quality_plan(
            requires_build=requires_build,
            requires_runtime=requires_runtime,
        ),
        "next_steps": [
            "Read the full charter and capability profile for every selected Engineer.",
            "Confirm task scope and acceptance criteria with the project context.",
            "Use host-native subagents only when independently verified; otherwise record same_session handoffs.",
            "Execute work through host Agent tools and record real evidence.",
        ],
    }


@mcp.tool()
def get_execution_contract(plan: dict[str, Any],
                           native_subagents_verified: bool = False) -> dict[str, Any]:
    """Return safe host-execution boundaries; this tool does not execute project work."""
    return build_execution_contract(
        plan, {"native_subagents": bool(native_subagents_verified)}
    )


@mcp.tool()
def get_quality_plan(requires_build: bool = False, requires_runtime: bool = False,
                     change_kind: str = "software") -> dict[str, Any]:
    """Return required test and evidence gates without claiming that tests were run."""
    return build_quality_plan(
        requires_build=requires_build,
        requires_runtime=requires_runtime,
        change_kind=change_kind,
    )


@mcp.tool()
def remember_project_knowledge(category: str, fact: str, evidence: str) -> dict[str, Any]:
    """Store a verified, non-secret project fact with its evidence reference."""
    return remember_fact(KNOWLEDGE_STORE_FILE, category, fact, evidence)


@mcp.tool()
def search_project_knowledge(query: str, limit: int = 5) -> dict[str, Any]:
    """Search durable project facts using transparent lexical matching."""
    try:
        return search_facts(KNOWLEDGE_STORE_FILE, query, limit)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return {"status": "FAIL", "reason": f"Knowledge store could not be read safely: {exc}", "results": []}


@mcp.tool()
def framework_capabilities() -> dict[str, Any]:
    """Describe available framework modules and supported MCP client templates."""
    adapter_file = FRAMEWORK_ROOT / "Agent Adapters" / "agent_support_matrix.json"
    policy_file = FRAMEWORK_ROOT / "Memory & Knowledge Engine" / "knowledge_policy.json"
    try:
        adapters = json.loads(adapter_file.read_text(encoding="utf-8"))
        knowledge = json.loads(policy_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "FAIL", "reason": f"Framework capability metadata is invalid: {exc}"}
    return {
        "status": "PASS",
        "connection": "This MCP tool invocation confirms the current MCP request reached the framework.",
        "agent_support": adapters,
        "native_subagent_dispatch": "NOT VERIFIED; must be tested through the host Agent's own documented capabilities.",
        "knowledge_policy": knowledge,
    }


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
