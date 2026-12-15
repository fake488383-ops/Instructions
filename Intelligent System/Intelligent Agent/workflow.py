"""Top-level workflow orchestration for the Intelligent Agent."""
from __future__ import annotations

from typing import Any

from planner import create_plan


def prepare_workflow(prompt: str) -> dict[str, Any]:
    plan = create_plan(prompt)
    return {
        "system": "Intelligent System",
        "component": "Intelligent Agent",
        "status": "PLAN_REQUEST_CREATED",
        "plan": plan,
        "next_step": (
            "The connected AI Agent must analyze/refine this plan and execute it through "
            "the authorized host tools. Execution and QA are not claimed by this preparation step."
        ),
    }
