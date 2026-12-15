"""Prompt-to-plan boundary; detailed reasoning is supplied by the connected AI agent."""
from __future__ import annotations

from typing import Any
from Core.task_manager import create_task


def create_plan(prompt: str) -> dict[str, Any]:
    clean_prompt = prompt.strip()
    if not clean_prompt:
        raise ValueError("Prompt must not be empty.")

    task = create_task(clean_prompt)
    return {
        "task": task,
        "planning_status": "REQUESTED",
        "required_decisions": [
            "Analyze the existing project and user acceptance criteria",
            "Choose architecture and exact file locations before editing",
            "Select only relevant Engineer profiles",
            "Identify required tools and verify them before installation",
            "Define automated and practical QA acceptance checks",
            "Define completion evidence and final report contents",
        ],
        "note": (
            "This module records the planning request. Full AI reasoning and plan refinement "
            "must be performed by the connected AI Agent; no model/API is assumed here."
        ),
    }
