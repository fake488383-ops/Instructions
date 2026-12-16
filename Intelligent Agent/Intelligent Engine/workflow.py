"""Top-level workflow entry point and fast-execution policy for Intelligent Engine."""
from __future__ import annotations

from typing import Any

from planner import create_plan
from lifecycle_manager import run_due_cleanup
from readiness_manager import evaluate_readiness_from_file


def _fast_execution_contract() -> dict[str, Any]:
    """Return the execution policy consumed by the connected IDE AI Agent."""
    return {
        "profile": "FAST_SELECTIVE_PARALLEL",
        "execution_owner": "Connected IDE AI Agent",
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
            "After all selected Engineer self-tests pass, run QA Automation Engineer and QA Testing Engineer independently in parallel where their test activities do not conflict.",
            "If QA finds defects, route only the evidenced defects to their responsible Domain Engineers; do not restart unrelated Engineers.",
            "After fixes and Engineer self-tests, rerun both QA tracks for the affected acceptance criteria; expand regression scope only when risk or shared changes justify it.",
            "Diagnose each failure before retrying. Do not repeat an unchanged failed action; report hard blockers with evidence.",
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
    """Route Follow AGENTS.md to readiness-only evaluation; otherwise prepare fast execution."""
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
        return {
            "system": "Intelligent Agent",
            "component": "Intelligent Engine",
            "mode": "READINESS_ONLY",
            "status": readiness["status"],
            "development_ready": readiness["development_ready"],
            "readiness": readiness,
            "lifecycle_maintenance": maintenance,
            "next_step": (
                "All mandatory readiness gates have evidence-backed PASS. Development may begin."
                if readiness["development_ready"]
                else "Continue live MCP, Engine, all-25-Engineer, QA, and runtime verification. Do not begin product development."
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
