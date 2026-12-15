"""Top-level workflow entry point for Intelligent Engine."""
from __future__ import annotations

from typing import Any

from planner import create_plan
from lifecycle_manager import run_due_cleanup
from readiness_manager import evaluate_readiness_from_file


def prepare_workflow(prompt: str) -> dict[str, Any]:
    """Route Follow AGENTS.md to readiness-only evaluation; otherwise prepare a task."""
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
        "status": "PLAN_REQUEST_CREATED",
        "plan": plan,
        "lifecycle_maintenance": maintenance,
        "next_step": (
            "The connected AI Agent must analyze/refine this plan and execute it through "
            "the authorized host tools. Execution and QA are not claimed by this preparation step."
        ),
    }
