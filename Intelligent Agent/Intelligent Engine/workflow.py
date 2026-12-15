"""Top-level workflow orchestration for Intelligent Engine."""
from __future__ import annotations

from typing import Any

from planner import create_plan\nfrom lifecycle_manager import run_due_cleanup


def prepare_workflow(prompt: str) -> dict[str, Any]:
    maintenance = run_due_cleanup()\n    plan = create_plan(prompt)
    return {
        "system": "Intelligent Agent",
        "component": "Intelligent Engine",
        "status": "PLAN_REQUEST_CREATED",\n        "lifecycle_maintenance": maintenance,
        "plan": plan,
        "next_step": (
            "The connected AI Agent must analyze/refine this plan and execute it through "
            "the authorized host tools. Execution and QA are not claimed by this preparation step."
        ),
    }
