"""Deterministic development planning helpers.

This module prepares evidence-friendly work plans from the canonical Engineer
profiles. It does not replace the host Agent's reasoning or claim to be an LLM.
"""
from __future__ import annotations

import re
from typing import Any

TOKEN_RE = re.compile(r"[a-z0-9+#./-]+")

PHASES = [
    {"id": "discovery", "title": "Project discovery", "owner": "Architecture Engineer"},
    {"id": "design", "title": "Technical design", "owner": "Architecture Engineer"},
    {"id": "implementation", "title": "Implementation", "owner": "RELEVANT_ENGINEERS"},
    {"id": "verification", "title": "Independent verification", "owner": "QA_ENGINEERS"},
    {"id": "governance", "title": "Governance completion review", "owner": "Governance Engine"},
]


def _tokens(value: str) -> set[str]:
    return set(TOKEN_RE.findall(value.casefold()))


def build_development_plan(
    task_description: str,
    roles: list[dict[str, Any]],
    *,
    requires_build: bool = False,
    requires_runtime: bool = False,
) -> dict[str, Any]:
    """Rank relevant profiles and create role-scoped work packets."""
    if not task_description.strip():
        return {"status": "FAIL", "reason": "Task description is required."}

    task_tokens = _tokens(task_description)
    ranked: list[dict[str, Any]] = []
    for role in roles:
        profile = role.get("profile", {})
        terms = profile.get("task_keywords", []) + profile.get("capabilities", [])
        matched = sorted({
            str(term).casefold()
            for term in terms
            if _tokens(str(term)) & task_tokens
        })
        if matched:
            ranked.append({
                "engineer": role.get("name", role.get("folder_name", "Unknown Engineer")),
                "score": len(matched),
                "matched_terms": matched,
            })

    ranked.sort(key=lambda item: (-item["score"], item["engineer"]))
    selected = [item["engineer"] for item in ranked]
    work_packets = [
        {
            "engineer": item["engineer"],
            "objective": f"Own only the {item['engineer']} domain work relevant to the request.",
            "inputs": ["task description", "project discovery findings", "relevant Engineer charter"],
            "required_outputs": ["implementation or review result", "self-check result", "evidence reference"],
            "independent_session": "Use only if the host Agent confirms native subagent support.",
        }
        for item in ranked
    ]

    phases = [dict(phase) for phase in PHASES]
    if not requires_build:
        phases[3]["title"] = "Testing and independent verification"
    gates = {
        "tests": True,
        "manual_qa": True,
        "automated_qa": True,
        "acceptance": True,
        "build": bool(requires_build),
        "runtime": bool(requires_runtime),
    }
    return {
        "status": "READY_FOR_AGENT_REVIEW" if selected else "NEEDS_AGENT_REVIEW",
        "planning_method": "profile keyword overlap; the active Agent must inspect full charters and confirm scope",
        "selected_engineers": selected,
        "ranked_engineers": ranked,
        "work_packets": work_packets,
        "phases": phases,
        "required_gates": gates,
        "limitations": [
            "This planner is deterministic and does not perform LLM reasoning.",
            "The active host Agent must review project context and finalize Engineer selection.",
            "Planning does not dispatch subagents or execute project changes.",
        ],
    }
