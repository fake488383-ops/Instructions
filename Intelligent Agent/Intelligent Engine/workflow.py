"""Top-level workflow entry point and fast-execution policy for Intelligent Engine."""
from __future__ import annotations

from typing import Any

from planner import create_plan
from lifecycle_manager import run_due_cleanup
from readiness_manager import evaluate_readiness_from_file
from coordination_manager import build_next_action
import json


def _readiness_recovery_contract() -> dict[str, Any]:
    """Define the Engine-owned repair/retest loop for initial readiness failures."""
    return {
        "recovery_owner": "Intelligent Engine",
        "execution_owner": "Connected IDE AI Agent through existing MCP host capabilities",
        "qa_reporting_owner": "QA Testing Engineer reports findings only to Intelligent Engine",
        "policy": [
            "Do not stop at the first fixable build, EXE launch, startup, GUI, or E2E failure.",
            "Capture the exact command, build configuration, artifact path, exit code, error output, and reproducible steps before changing anything.",
            "Classify the cause and route the repair to the responsible Domain Engineer; use the narrowest owner and do not make QA Engineers repair product code outside their domains.",
            "For application build or EXE launch defects, assign the responsible product Engineer (for example Backend, Frontend, Cross-Platform, Release, or Architecture) based on evidence; do not assume the owner before diagnosis.",
            "The assigned Engineer fixes the defect, rebuilds the affected Debug or Release target when applicable, and performs a domain self-test.",
            "QA Testing Engineer independently repeats the failed launch and affected manual/E2E checks after the repair.",
            "If a retest exposes another fixable defect, create a new evidence-backed assignment and repeat the repair/retest cycle.",
            "Run relevant QA Automation regression checks after each repair; repeat both QA tracks for the affected acceptance criteria before closing the defect.",
            "Do not repeat an unchanged failed command. Diagnose first, then change code, configuration, build settings, or the test environment as justified by evidence.",
            "Continue until every mandatory applicable check passes. If progress genuinely requires unavailable hardware, credentials, permission, external service, or user-only action, record the exact blocker and continue all independent checks.",
            "Never mark a fixable software/build/launch defect as BLOCKED merely because the first attempt failed. Use FAIL for a reproduced defect under repair; reserve BLOCKED for a genuine external limitation.",
            "Never claim Development Ready while any required check is FAIL, BLOCKED, missing, stale, or lacks evidence.",
            "Every Engineer submits a structured report to Intelligent Engine through MCP; QA Automation and QA Testing submit separate evidence-backed reports to Intelligent Engine. The Engine evaluates these reports and owns the final decision.",
            "Host and Intelligent Agent infrastructure issues are diagnosed and coordinated by Intelligent Engine, then executed by the connected AI Agent through authorized MCP host capabilities; do not assign host-only work to a Domain Engineer.",
            "Do not add product features or perform ordinary product development during Follow AGENTS.md readiness-only verification. Only readiness repairs explicitly required to make the existing project/system verifiable are permitted.",
            "At each pause or yield, print the Task Final Report table in the connected AI Agent conversation; do not create a report file."
        ],
        "retry_policy": {
            "unbounded_identical_retries": False,
            "required_before_retry": "New diagnosis and a meaningful corrective change or a documented environmental change",
            "completion_condition": "All mandatory applicable checks have fresh evidence-backed PASS; justified NOT_APPLICABLE is accepted only where the readiness gate permits it.",
            "hard_blocker_behavior": "Report the exact blocker and unperformed checks, preserve Not Ready, and resume when the missing capability becomes available."
        },
        "boundary": "Intelligent Engine owns diagnosis coordination, Engineer assignment, monitoring, repair/retest decisions, and final readiness decision. The connected IDE AI Agent performs authorized host operations. MCP Server remains a connection/capability gateway and passive evidence store only."
    }


def _fast_execution_contract() -> dict[str, Any]:
    """Return the execution policy consumed by the connected IDE AI Agent."""
    return {
        "profile": "FAST_SELECTIVE_PARALLEL",
        "execution_owner": "Connected IDE AI Agent",
        "reporting_owner": "Intelligent Engine",
        "report_transport": "Structured Engineer and QA reports are submitted through MCP evidence tools; MCP stores raw evidence only.",
        "coordination_owner": "Intelligent Engine",
        "mcp_role": "Connection and authorized host-capability gateway only",
        "engineer_selection": (
            "Select only the minimum relevant Domain Engineers for this task. "
            "Do not activate all 23 Domain Engineers for ordinary development."
        ),
        "execution_rules": [
            "Inspect the relevant project areas once; avoid repeated whole-project scans.",
            "Decompose the task into small deliverables with explicit owners, acceptance criteria, and file scopes.",
            "Build a dependency graph before execution.",
            "Run independent Engineer work in parallel when file ownership, dependencies, and host capacity allow.",
            "Serialize only tasks that depend on earlier results or modify overlapping/conflicting files.",
            "Activate each selected Engineer once with concise task context; share only relevant findings and interfaces.",
            "Batch independent MCP tool calls and independent read-only checks instead of waiting between each call.",
            "Do not poll or request status after every small action; collect evidence at meaningful checkpoints.",
            "Reuse compatible installed tools and shared Tool Manager resources; install a tool only when the actual task requires it.",
            "Let each selected Domain Engineer perform its basic self-test after its implementation batch.",
            "Require each selected Engineer to submit a structured evidence-backed report to Intelligent Engine through MCP; no Engineer reports to another Engineer or QA role.",
            "After all selected Engineer self-tests pass, run QA Automation Engineer and QA Testing Engineer independently in parallel where their test activities do not conflict.",
            "If QA finds defects, route only the evidenced defects to their responsible Domain Engineers; do not restart unrelated Engineers.",
            "After fixes and Engineer self-tests, rerun both QA tracks for the affected acceptance criteria; expand regression scope only when risk or shared changes justify it.",
            "Diagnose each failure before retrying. Do not repeat an unchanged failed action; report hard blockers with evidence.",
            "Submit every Engineer and QA report to Intelligent Engine through MCP evidence tools; the Engine evaluates all reports and owns the final outcome.",
            "Render the required Task Final Report directly in the connected AI Agent conversation whenever work pauses, stops, or yields control; do not create a report file."
        ],
        "parallelism_constraints": [
            "Never parallelize dependent work.",
            "Never allow concurrent writes to the same file or conflicting shared resources.",
            "Respect host CPU, memory, process, and tool concurrency limits.",
            "If safe parallel execution is unavailable, use the shortest dependency-respecting sequence."
        ],
        "efficiency_rules": [
            "Avoid redundant planning, repeated context loading, duplicate tool discovery, unnecessary approvals, and per-step MCP round trips.",
            "Keep task context scoped and reuse already collected project facts during the same task.",
            "Verify at deliverable/checkpoint boundaries rather than after every trivial operation.",
            "Do not skip required tests or evidence to make execution appear faster."
        ],
        "completion_gate": (
            "Implementation is not complete until selected Engineer self-tests and both required final-QA "
            "tracks have evidence-backed PASS, or a justified NOT_APPLICABLE accepted by the QA gate."
        ),
        "execution_claim": (
            "This contract defines the required execution behavior. Its presence is not proof that Engineers "
            "were dispatched or work was executed; the connected IDE AI Agent must perform the operations "
            "and provide actual evidence."
        ),
    }


def prepare_workflow(prompt: str) -> dict[str, Any]:
    """Route Follow AGENTS.md to readiness-only verification and recovery policy."""
    clean_prompt = prompt.strip()
    if not clean_prompt:
        raise ValueError("Prompt must not be empty.")

    maintenance = run_due_cleanup()
    normalized = clean_prompt.casefold()
    readiness_triggers = (
        "follow agents.md",
        "follow agent.md",
        "follow agent roadmap",
        "follow agent autonomy",
    )
    if any(trigger in normalized for trigger in readiness_triggers):
        readiness = evaluate_readiness_from_file()
        ready = readiness["development_ready"]
        return {
            "system": "Intelligent Agent",
            "component": "Intelligent Engine",
            "mode": "READINESS_ONLY",
            "status": readiness["status"],
            "development_ready": ready,
            "readiness": readiness,
            "recovery_contract": _readiness_recovery_contract(),
            "lifecycle_maintenance": maintenance,
            "next_step": (
                "All mandatory readiness gates have evidence-backed PASS. Development may begin."
                if ready
                else "Execute the readiness verification and recovery contract: diagnose each fixable failure, assign it to the responsible Engineer, repair, rebuild, and retest. Do not begin product development until the Engine confirms every mandatory gate."
            ),
        }

    plan = create_plan(clean_prompt)
    return {
        "system": "Intelligent Agent",
        "component": "Intelligent Engine",
        "mode": "DEVELOPMENT",
        "status": "EXECUTION_CONTRACT_READY",
        "plan": plan,
        "execution_contract": _fast_execution_contract(),
        "lifecycle_maintenance": maintenance,
        "next_step": (
            "The connected IDE AI Agent must consume this contract, select only relevant Engineers, "
            "dispatch independent work in parallel, respect dependencies/conflicting file ownership, "
            "complete Engineer self-tests, then run both final-QA tracks and report evidence. "
            "This preparation response does not claim that execution has started or completed."
        ),
    }


def evaluate_task_workflow(task_id: str) -> dict[str, Any]:
    """Read MCP's raw task evidence and let Intelligent Engine decide the next stage."""
    from config import MCP_SERVER_ROOT
    if not task_id or not task_id.strip():
        raise ValueError("task_id must not be empty.")
    session_path = MCP_SERVER_ROOT / "runtime" / "session.json"
    try:
        session = json.loads(session_path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return {"status": "EVIDENCE_UNAVAILABLE", "task_id": task_id,
                "next_owner": "Connected AI Agent", "reason": "MCP task evidence store could not be read."}
    task = (session.get("tasks") or {}).get(task_id)
    if not isinstance(task, dict):
        return {"status": "TASK_NOT_FOUND", "task_id": task_id}
    decision = build_next_action(task)
    from report_manager import build_final_report
    from coordination_manager import evaluate_engineering_gate, evaluate_qa_gate
    engineering_gate = evaluate_engineering_gate(task)
    qa_gate = evaluate_qa_gate(task)
    qa_status = "PASS" if qa_gate["status"] == "PASS" else "FAIL" if qa_gate["status"] == "REPAIR_REQUIRED" else "BLOCKED"
    evidence = []
    for report in (task.get("engineer_reports") or {}).values():
        evidence.append({"source": report.get("engineer"), "status": report.get("status"), "evidence": report.get("evidence", []), "self_test": report.get("self_test", {})})
    evidence.extend({"source": "Connected AI Agent", **item} for item in task.get("host_operations", []))
    qa_results = {"QA Automation Engineer": task.get("qa", {}).get("automation"), "QA Testing Engineer": task.get("qa", {}).get("manual")}
    final_report = build_final_report(
        {**task, "prompt": task.get("user_prompt", task.get("prompt", "")),
         "engineering_summary": evidence, "suggestions": task.get("suggestions", [])},
        {"status": "PASS" if engineering_gate["status"] == "PASS" else "INCOMPLETE", "gate": engineering_gate},
        {"status": qa_status, "results": qa_results, "gate": qa_gate}, evidence)
    decision["final_report"] = final_report["markdown"]
    decision["final_report_status"] = final_report["status"]
    decision["task_id"] = task_id
    decision["evidence_source"] = "MCP Server raw task evidence; decisions owned by Intelligent Engine"
    return decision
