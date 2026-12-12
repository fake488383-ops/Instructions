"""MCP workflow gate for Intelligent System."""
from __future__ import annotations
import json
import ast
import hashlib
import os
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from mcp.server.fastmcp import FastMCP
CONFIG_ROOT = Path(__file__).resolve().parent
ROOT = CONFIG_ROOT.parent
import sys
sys.path.insert(0, str(ROOT / "Autonomous Engine"))
from self_healing_engine import validate_attempt_budget, has_failed_strategy, status_after_attempt, status_after_verification
sys.path.insert(0, str(ROOT / "Autonomous Engine"))
from adaptive_learning_engine import record_experience_entry, search_experience_entries, validate_experience_entry

from self_optimization_engine import audit_project
STATE = Path(os.environ.get("INTELLIGENT_SYSTEM_STATE", str(ROOT / ".intelligent_system_state.json")))
STATUSES = {"PASS", "FAIL", "BLOCKED", "NOT_VERIFIED"}
mcp = FastMCP("Intelligent System")

def now() -> str:
    return datetime.now(timezone.utc).isoformat()

def load() -> dict[str, Any]:
    if not STATE.exists():
        return {"task_id": None, "phase": "idle"}
    try:
        value = json.loads(STATE.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {"task_id": None, "phase": "state_error"}
    except (OSError, json.JSONDecodeError):
        return {"task_id": None, "phase": "state_error"}

def save(value: dict[str, Any]) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix="intelligent-system-", suffix=".tmp", dir=str(STATE.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(value, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(tmp, STATE)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def require_task(value: dict[str, Any]) -> None:
    if not value.get("task_id"):
        raise ValueError("Active task nahi. Pehle start_task call karo.")

def verify_evidence_payload(evidence: str, expected_task_id: str | None = None) -> dict[str, Any]:
    """Require a structured manifest and verify evidence files before accepting PASS."""
    try:
        manifest = json.loads(evidence)
    except (TypeError, json.JSONDecodeError):
        raise ValueError("PASS ke liye evidence plain text nahi; structured JSON evidence manifest hona chahiye.")
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
        raise ValueError("Evidence manifest schema_version 1 required hai.")
    if expected_task_id and manifest.get("task_id") != expected_task_id:
        raise ValueError("Evidence manifest task_id active task se match nahi karta.")
    commands = manifest.get("commands")
    artifacts = manifest.get("artifacts")
    if not isinstance(commands, list) or not commands:
        raise ValueError("Evidence manifest mein executed command records required hain.")
    if not isinstance(artifacts, list) or not artifacts:
        raise ValueError("Evidence manifest mein verified artifact files required hain.")
    evidence_root = (ROOT.parent / "qa-evidence").resolve()
    verified = []
    for command in commands:
        if not isinstance(command, dict) or not isinstance(command.get("exit_code"), int) or not command.get("command") or not command.get("executed_at"):
            raise ValueError("Har command record mein command, executed_at aur integer exit_code required hain.")
        if command["exit_code"] != 0:
            raise ValueError(f"Evidence command failed: {command.get('command', 'unknown')}")
    for artifact in artifacts:
        if not isinstance(artifact, dict) or not artifact.get("path") or not artifact.get("sha256"):
            raise ValueError("Har artifact mein path aur sha256 required hain.")
        candidate = (evidence_root / str(artifact["path"])).resolve()
        try:
            candidate.relative_to(evidence_root)
        except ValueError:
            raise ValueError("Evidence artifact qa-evidence directory ke bahar point nahi kar sakta.")
        if not candidate.is_file():
            raise ValueError(f"Evidence artifact file nahi mili: {artifact['path']}")
        digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
        if digest.lower() != str(artifact["sha256"]).lower():
            raise ValueError(f"Evidence SHA-256 mismatch: {artifact['path']}")
        verified.append({"path": str(candidate), "sha256": digest})
    return {"verified": True, "task_id": manifest.get("task_id"),
            "command_count": len(commands), "artifacts": verified}


def check_status(status: str, evidence: str) -> str:
    status = status.strip().upper()
    if status not in STATUSES:
        raise ValueError("Status PASS, FAIL, BLOCKED ya NOT_VERIFIED hona chahiye.")
    if status == "PASS" and not evidence.strip():
        raise ValueError("PASS ke liye actual evidence lazmi hai.")
    return status

@mcp.tool()
def get_system_capabilities() -> dict[str, Any]:
    """Return the host-neutral MCP contract and required first-connection checks."""
    return {
        "system": "Intelligent System",
        "protocol": "MCP",
        "transport": "stdio",
        "host_restriction": None,
        "compatible_host_requirements": [
            "launch_stdio_mcp_server",
            "discover_mcp_tools",
            "invoke_mcp_tools"
        ],
        "required_handshake": ["get_system_capabilities", "get_workflow_status"],
        "implementation_agent": "connected_mcp_client",
        "engineer_roles": ["QA Automation Engineer", "QA Testing Engineer"],
        "engineer_count": 2,
        "workflow_validation_tool": "validate_workflow_configuration",
        "readiness_entry_point": "../AGENTS.md",
        "readiness_instructions": "Core Configuration/README.md",
        "readiness_only_no_product_development": True,
        "autonomous_self_healing": True,
        "adaptive_intelligence": True,
        "learning_tools": ["record_experience", "search_experiences", "validate_experience"],
        "recovery_tools": ["start_recovery", "record_recovery_attempt", "complete_recovery", "get_recovery_status"],
        "recovery_execution_owner": "connected_mcp_client",
        "recovery_requires_independent_retest": True,
        "connection_indicator_alone_is_proof": False
    }



@mcp.tool()
def validate_workflow_configuration() -> dict[str, Any]:
    """Validate that the live server source, JSON tool registry, workflow and two QA roles agree."""
    config_path = CONFIG_ROOT / "intelligent_system.config.json"
    if not config_path.is_file():
        return {"status": "FAIL", "errors": [f"Configuration file missing: {config_path}"]}
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
        source = Path(__file__).read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(__file__))
    except (OSError, json.JSONDecodeError, SyntaxError) as exc:
        return {"status": "FAIL", "errors": [f"Unable to inspect server/configuration: {exc}"]}

    actual_tools: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for decorator in node.decorator_list:
            if (isinstance(decorator, ast.Call)
                    and isinstance(decorator.func, ast.Attribute)
                    and isinstance(decorator.func.value, ast.Name)
                    and decorator.func.value.id == "mcp"
                    and decorator.func.attr == "tool"):
                actual_tools.add(node.name)

    configured_tools = set(config.get("mcp_tools", []))
    expected_roles = {"QA Automation Engineer", "QA Testing Engineer"}
    engineer_config = config.get("engineers", {})
    allowed_roles = set(engineer_config.get("allowed", []))
    workflow = config.get("workflow", [])
    expected_workflow = [
        "user_prompt",
        "intelligent_system_analysis_and_planning",
        "ai_agent_execution",
        "qa_automation_engineer",
        "qa_testing_engineer",
        "final_report",
    ]

    errors: list[str] = []
    if actual_tools != configured_tools:
        errors.append("MCP tool registry mismatch: "
                      f"missing_from_config={sorted(actual_tools - configured_tools)}, "
                      f"stale_in_config={sorted(configured_tools - actual_tools)}")
    if engineer_config.get("expected_count") != 2 or allowed_roles != expected_roles:
        errors.append("Engineer configuration must contain exactly QA Automation Engineer "
                      "and QA Testing Engineer.")
    if engineer_config.get("additional_engineers_allowed") is not False:
        errors.append("Additional engineer roles must remain disabled.")
    if workflow != expected_workflow:
        errors.append("Configured workflow order does not match the required execution/QA sequence.")
    if config.get("qa_policy", {}).get("automation_before_manual") is not True:
        errors.append("Automation QA must run before Manual QA.")
    if config.get("qa_policy", {}).get("manual_qa_requires_automation_pass") is not True:
        errors.append("Manual QA must require Automation QA PASS.")
    if config.get("qa_policy", {}).get("final_report_requires_both_qa_pass") is not True:
        errors.append("Final report must require both QA PASS results.")

    return {
        "status": "FAIL" if errors else "PASS",
        "errors": errors,
        "server_file": str(Path(__file__).resolve()),
        "config_file": str(config_path.resolve()),
        "server_tool_count": len(actual_tools),
        "configured_tool_count": len(configured_tools),
        "engineer_count": engineer_config.get("expected_count"),
        "engineer_roles": sorted(allowed_roles),
        "workflow": workflow,
    }


@mcp.tool()
def start_task(user_prompt: str, analysis: str, execution_plan: str) -> dict[str, Any]:
    """Register task and automatically retrieve relevant verified lessons."""
    if not all(x.strip() for x in (user_prompt, analysis, execution_plan)):
        raise ValueError("Prompt, analysis aur execution plan required hain.")
    lesson_query = "\n".join((user_prompt.strip(), analysis.strip(), execution_plan.strip()))
    lessons = search_experience_entries(
        ROOT / "Autonomous Engine" / "experience_history.jsonl",
        lesson_query
    )
    value = {"task_id": str(uuid.uuid4()), "created_at": now(), "updated_at": now(),
             "user_prompt": user_prompt.strip(), "analysis": analysis.strip(),
             "execution_plan": execution_plan.strip(), "phase": "execution",
             "execution": None, "automation_qa": None, "manual_qa": None,
             "relevant_verified_lessons": lessons.get("experiences", [])}
    save(value)
    return {"status": "READY_FOR_EXECUTION", "task_id": value["task_id"],
            "relevant_verified_lessons": lessons.get("experiences", []),
            "lesson_count": lessons.get("count", 0),
            "instruction": "Check each lesson against current project context and use applicable lessons in actual implementation.",
            "optimization_instruction": "Apply Autonomous Engineering Intelligence on every task. Infer the appropriate inspection and action scope from the user intent, repository architecture, established conventions, changed-file/dependency impact, uncertainty, risk and available evidence. Inspect the context needed to make a sound decision; expand to broader project or framework audits when dependencies, shared components, system health, uncertainty or material risks justify it. Do not perform an indiscriminate whole-project audit, unrelated optimization or unnecessary tests/tools for every small change. Independently determine correct file/folder destinations and names, preserve or improve established consistency, and choose only genuinely required capabilities and QA tools. Reuse verified tools; discover, install in the owning isolated QA Tools directory, and verify missing task-relevant tools only when needed. Run the appropriate self-optimization, impact, health and verified-learning mechanisms based on context and signals. Discover meaningful defects and improvements, prioritize by impact/confidence/risk, and implement safe in-scope work through this connected AI Agent rather than stopping at recommendations. Diagnose failures, use a distinct evidence-based safe repair strategy, run focused tests and justified regression, then QA Automation followed by QA Testing where applicable. Re-audit affected areas, record exact files, rollback protection and before/after evidence. Learn only from independently verified outcomes and validate lessons against current context. Never claim checks, capabilities, installations or improvements that were not actually verified."}

@mcp.tool()
def record_execution(execution_summary: str, changed_files: str, evidence: str) -> dict[str, Any]:
    """Record AI Agent implementation evidence and unlock Automation QA."""
    value = load()
    require_task(value)
    if value.get("phase") not in {"execution", "rework"}:
        raise ValueError("Execution is not expected in current workflow phase.")
    if not execution_summary.strip() or not evidence.strip():
        raise ValueError("Execution summary aur actual evidence required hain.")
    value["execution"] = {"summary": execution_summary.strip(), "changed_files": changed_files.strip(),
                          "evidence": evidence.strip(), "recorded_at": now()}
    value["automation_qa"] = None
    value["manual_qa"] = None
    value["phase"] = "automation_qa"
    value["updated_at"] = now()
    save(value)
    return {"status": "READY_FOR_AUTOMATION_QA", "task_id": value["task_id"]}

@mcp.tool()
def record_automation_qa(status: str, summary: str, evidence: str) -> dict[str, Any]:
    """Record automated test result; only PASS unlocks Manual QA."""
    value = load()
    require_task(value)
    if value.get("phase") != "automation_qa":
        raise ValueError("Automation QA se pehle AI Agent execution record lazmi hai.")
    status = check_status(status, evidence)
    evidence_check = verify_evidence_payload(evidence, value.get("task_id")) if status == "PASS" else None
    value["automation_qa"] = {"status": status, "summary": summary.strip(),
                              "evidence": evidence.strip(), "evidence_verification": evidence_check, "recorded_at": now()}
    value["manual_qa"] = None
    value["phase"] = "manual_qa" if status == "PASS" else "rework"
    value["updated_at"] = now()
    save(value)
    return {"status": "READY_FOR_MANUAL_QA" if status == "PASS" else "RETURN_TO_AI_AGENT"}

@mcp.tool()
def record_manual_qa(status: str, summary: str, evidence: str) -> dict[str, Any]:
    """Record manual application verification; only PASS completes the workflow."""
    value = load()
    require_task(value)
    if value.get("phase") != "manual_qa" or (value.get("automation_qa") or {}).get("status") != "PASS":
        raise ValueError("Manual QA se pehle Automation QA ka PASS lazmi hai.")
    status = check_status(status, evidence)
    evidence_check = verify_evidence_payload(evidence, value.get("task_id")) if status == "PASS" else None
    value["manual_qa"] = {"status": status, "summary": summary.strip(),
                          "evidence": evidence.strip(), "evidence_verification": evidence_check, "recorded_at": now()}
    learning = None
    if status == "PASS":
        auto = value["automation_qa"]
        lesson = (
            "Verified implementation and repair approach: " + value["execution"]["summary"]
            + " | Automation QA: " + auto["summary"]
            + " | Manual QA: " + summary.strip()
        )[:3000]
        evidence_reference = (
            f"task_id={value['task_id']}; Automation QA manifest verified; "
            "Manual QA manifest verified; artifact SHA-256 checks passed"
        )[:1000]
        try:
            recorded = record_experience_entry(
                ROOT / "Autonomous Engine" / "experience_history.jsonl",
                value["user_prompt"][:2000], "completed_task", "PASS", lesson, evidence_reference
            )
            learning = validate_experience_entry(
                ROOT / "Autonomous Engine" / "experience_history.jsonl",
                recorded["experience_id"], "PASS", evidence_reference,
                "QA Automation Engineer + QA Testing Engineer"
            )
        except (OSError, ValueError) as exc:
            learning = {"status": "LEARNING_NOT_RECORDED", "reason": str(exc)}
        value["learning"] = learning
    value["phase"] = "complete" if status == "PASS" else "rework"
    value["updated_at"] = now()
    save(value)
    return {"status": "WORKFLOW_COMPLETE" if status == "PASS" else "RETURN_TO_AI_AGENT",
            "learning": learning}

@mcp.tool()
def get_workflow_status() -> dict[str, Any]:
    """Return active workflow phase and recorded evidence."""
    return load()

@mcp.tool()
def generate_final_report() -> dict[str, Any]:
    """Return report data only after both QA roles have evidence-backed PASS."""
    value = load()
    require_task(value)
    auto = value.get("automation_qa") or {}
    manual = value.get("manual_qa") or {}
    if value.get("phase") != "complete" or auto.get("status") != "PASS" or manual.get("status") != "PASS":
        raise ValueError("Final Report locked: Automation QA aur Manual QA dono ka evidence-backed PASS required hai.")
    return {"status": "PASS", "task_id": value["task_id"], "user_prompt": value["user_prompt"],
            "analysis": value["analysis"], "execution_plan": value["execution_plan"],
            "execution": value["execution"], "automation_qa": auto, "manual_qa": manual,
            "completed_at": value["updated_at"],
            "report_instruction": "Root AGENTS.md ka existing Task Final Report format use karo; sirf verified facts likho."}


@mcp.tool()
def start_recovery(problem: str, category: str, severity: str, evidence: str, max_attempts: int | None = None) -> dict[str, Any]:
    """Open a universal recovery case for any project/framework/agent/tool/build/runtime problem."""
    if not all(x.strip() for x in (problem, category, severity, evidence)):
        raise ValueError("Problem, category, severity aur initial evidence required hain.")
    if severity.strip().upper() not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
        raise ValueError("Severity LOW, MEDIUM, HIGH ya CRITICAL honi chahiye.")
    validate_attempt_budget(max_attempts)
    value = load()
    cases = value.setdefault("recovery_cases", [])
    case = {"recovery_id": str(uuid.uuid4()), "problem": problem.strip(),
            "category": category.strip(), "severity": severity.strip().upper(),
            "initial_evidence": evidence.strip(), "status": "diagnosing",
            "max_attempts": max_attempts, "attempts": [], "created_at": now(), "updated_at": now()}
    cases.append(case)
    save(value)
    return {"status": "RECOVERY_OPENED", "recovery_id": case["recovery_id"],
            "max_attempts": max_attempts, "next_action": "diagnose_root_cause_and_select_a_safe_repair_strategy"}


@mcp.tool()
def record_recovery_attempt(recovery_id: str, diagnosis: str, strategy: str, action_taken: str,
                            result: str, evidence: str, rollback_summary: str = "") -> dict[str, Any]:
    """Record a repair attempt and prevent repeating an identical failed strategy."""
    value = load()
    case = next((x for x in value.get("recovery_cases", []) if x.get("recovery_id") == recovery_id), None)
    if not case:
        raise ValueError("Recovery case nahi mila.")
    if case.get("status") not in {"diagnosing", "retry_ready"}:
        raise ValueError("Recovery case ab attempt ke liye open nahi hai.")
    if not all(x.strip() for x in (diagnosis, strategy, action_taken, result, evidence)):
        raise ValueError("Diagnosis, strategy, action, result aur evidence required hain.")
    result = result.strip().upper()
    if result not in {"FIXED", "FAILED", "BLOCKED"}:
        raise ValueError("Result FIXED, FAILED ya BLOCKED hona chahiye.")
    if result == "FAILED" and has_failed_strategy(case["attempts"], strategy):
        raise ValueError("Same failed strategy repeat nahi ho sakti; alternate strategy ya new evidence required hai.")
    attempt = {"number": len(case["attempts"]) + 1, "diagnosis": diagnosis.strip(),
               "strategy": strategy.strip(), "action_taken": action_taken.strip(), "result": result,
               "evidence": evidence.strip(), "rollback_summary": rollback_summary.strip(), "recorded_at": now()}
    case["attempts"].append(attempt)
    case["status"] = status_after_attempt(result, len(case["attempts"]), case["max_attempts"])
    case["updated_at"] = now()
    save(value)
    return {"status": case["status"].upper(), "attempt": attempt["number"],
            "attempts_remaining": None if case["max_attempts"] is None else max(0, case["max_attempts"] - len(case["attempts"])),
            "next_action": "independent_retest_required" if result == "FIXED" else
                           ("request_user_approval_for_blocked_action" if result == "BLOCKED" else
                            ("choose_a_different_safe_strategy" if case["status"] == "retry_ready" else "stop_and_report_blocker"))}


@mcp.tool()
def complete_recovery(recovery_id: str, verification_status: str, verification_evidence: str,
                      verifier: str) -> dict[str, Any]:
    """Close recovery only after independent post-repair verification evidence."""
    value = load()
    case = next((x for x in value.get("recovery_cases", []) if x.get("recovery_id") == recovery_id), None)
    if not case:
        raise ValueError("Recovery case nahi mila.")
    if case.get("status") != "awaiting_verification":
        raise ValueError("Successful repair attempt aur retest stage required hai.")
    status = verification_status.strip().upper()
    if status not in {"PASS", "FAIL", "BLOCKED", "NOT_VERIFIED"} or not verification_evidence.strip() or not verifier.strip():
        raise ValueError("Valid verification status, evidence aur verifier required hain.")
    case["verification"] = {"status": status, "evidence": verification_evidence.strip(),
                            "verifier": verifier.strip(), "recorded_at": now()}
    case["status"] = status_after_verification(status, len(case["attempts"]), case["max_attempts"])
    case["updated_at"] = now()
    save(value)
    return {"status": case["status"].upper(),
            "attempts_remaining": None if case["max_attempts"] is None else max(0, case["max_attempts"] - len(case["attempts"])),
            "next_action": "recovery_closed" if status == "PASS" else
                           ("choose_an_alternate_repair_strategy" if case["status"] == "retry_ready" else "stop_and_report_or_request_approval")}


@mcp.tool()
def get_recovery_status(recovery_id: str = "") -> dict[str, Any]:
    """Return one recovery case or all recovery cases."""
    cases = load().get("recovery_cases", [])
    if recovery_id:
        case = next((x for x in cases if x.get("recovery_id") == recovery_id), None)
        if not case:
            raise ValueError("Recovery case nahi mila.")
        return case
    return {"count": len(cases), "recovery_cases": cases}


@mcp.tool()
def record_experience(task_summary: str, category: str, outcome: str, lesson: str, evidence_reference: str = "") -> dict[str, Any]:
    """Store a task experience as pending until independently validated."""
    return record_experience_entry(ROOT / "Autonomous Engine" / "experience_history.jsonl", task_summary, category, outcome, lesson, evidence_reference)

@mcp.tool()
def search_experiences(query: str, category: str = "", include_pending: bool = False) -> dict[str, Any]:
    """Retrieve relevant verified lessons; pending records are opt-in only."""
    return search_experience_entries(ROOT / "Autonomous Engine" / "experience_history.jsonl", query, category, include_pending)

@mcp.tool()
def validate_experience(experience_id: str, verification_status: str, verification_evidence: str, verifier: str) -> dict[str, Any]:
    """Promote a lesson only after independent evidence-backed PASS."""
    return validate_experience_entry(ROOT / "Autonomous Engine" / "experience_history.jsonl", experience_id, verification_status, verification_evidence, verifier)



@mcp.tool()
def run_self_optimization_audit(project_root: str, telemetry_path: str = "") -> dict[str, Any]:
    """Run a read-only, evidence-based project weakness and optimization audit."""
    root = Path(project_root).expanduser().resolve()
    allowed_root = ROOT.parent.resolve()
    try:
        root.relative_to(allowed_root)
    except ValueError as exc:
        raise ValueError("Audit sirf assigned project root ya uske subfolders ke andar allowed hai.") from exc
    telemetry = Path(telemetry_path).expanduser().resolve() if telemetry_path.strip() else None
    return audit_project(root, telemetry)


@mcp.tool()
def record_optimization_result(summary: str, outcome: str, changed_files: str,
                               before_after_metrics: str, verification_evidence: str) -> dict[str, Any]:
    """Persist an optimization outcome; PASS requires explicit verification evidence."""
    value = load()
    require_task(value)
    status = outcome.strip().upper()
    if status not in STATUSES:
        raise ValueError("Outcome PASS, FAIL, BLOCKED ya NOT_VERIFIED hona chahiye.")
    if not summary.strip():
        raise ValueError("Optimization summary required hai.")
    if status == "PASS" and not verification_evidence.strip():
        raise ValueError("PASS ke liye independent verification evidence required hai.")
    record = {"task_id": value["task_id"], "recorded_at": now(), "summary": summary.strip(),
              "outcome": status, "changed_files": changed_files.strip(),
              "before_after_metrics": before_after_metrics.strip(),
              "verification_evidence": verification_evidence.strip()}
    history = ROOT / "Autonomous Engine" / "optimization_history.jsonl"
    history.parent.mkdir(parents=True, exist_ok=True)
    with history.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    value.setdefault("optimizations", []).append(record)
    value["updated_at"] = now()
    save(value)
    return {"status": status, "task_id": value["task_id"], "recorded": True}


@mcp.tool()
def get_optimization_history(limit: int = 20) -> dict[str, Any]:
    """Return recent optimization records without modifying project files."""
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 200:
        raise ValueError("limit 1 se 200 ke darmiyan hona chahiye.")
    history = ROOT / "Autonomous Engine" / "optimization_history.jsonl"
    if not history.exists():
        return {"count": 0, "records": []}
    records = []
    for line in history.read_text(encoding="utf-8").splitlines():
        try:
            item = json.loads(line)
            if isinstance(item, dict):
                records.append(item)
        except json.JSONDecodeError:
            continue
    return {"count": len(records), "records": records[-limit:]}


if __name__ == "__main__":
    mcp.run()
