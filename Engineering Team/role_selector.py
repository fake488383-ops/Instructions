"""Deterministic capability-based Engineer selection (stdlib only).

This module ranks the canonical Engineer profiles; it does not dispatch agents.
A host runtime must still create real sessions and collect their evidence.
"""
from __future__ import annotations

import re
from typing import Any

TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9+#.-]*", re.I)
STOP_WORDS = {"the", "and", "for", "with", "from", "into", "this", "that", "task", "work", "make", "need"}


def _tokens(value: Any) -> set[str]:
    if isinstance(value, str):
        values = [value]
    elif isinstance(value, (list, tuple, set)):
        values = []
        for item in value:
            if isinstance(item, (str, int, float)):
                values.append(str(item))
            elif isinstance(item, (list, tuple, set)):
                values.extend(str(nested) for nested in item if isinstance(nested, (str, int, float)))
    else:
        values = []
    return {token.lower() for item in values for token in TOKEN_RE.findall(item.lower())
            if token.lower() not in STOP_WORDS and len(token) > 1}


def rank_engineers(task: dict[str, Any], profiles: list[dict[str, Any]],
                   *, limit: int | None = None, minimum_score: float = 0.08) -> dict[str, Any]:
    """Rank role profiles using task/profile keyword and capability overlap."""
    if not isinstance(task, dict):
        raise ValueError("task must be an object")
    if not isinstance(profiles, list):
        raise ValueError("profiles must be a list")

    task_terms = _tokens([
        task.get("title", ""), task.get("description", ""),
        task.get("acceptance_criteria", []), task.get("change_signals", []),
        task.get("required_capabilities", []), task.get("technology_stack", [])
    ])
    explicit = {str(x).strip().casefold() for x in task.get("required_engineer_roles", [])
                if isinstance(x, str) and x.strip()}
    ranked = []
    for profile in profiles:
        if not isinstance(profile, dict) or not isinstance(profile.get("name"), str):
            continue
        name = profile["name"]
        keywords = _tokens(profile.get("task_keywords", []))
        capabilities = _tokens(profile.get("capabilities", []))
        domain = _tokens(profile.get("domain_summary", ""))
        focus = _tokens(profile.get("verification_focus", []))
        weighted = (len(task_terms & keywords) * 3
                    + len(task_terms & capabilities) * 2
                    + len(task_terms & domain)
                    + len(task_terms & focus) * 0.5)
        denominator = max(1.0, len(task_terms) * 2.5)
        score = min(1.0, weighted / denominator)
        forced = name.casefold() in explicit
        if forced:
            score = max(score, 1.0)
        if score >= minimum_score:
            ranked.append({
                "name": name, "profile_id": profile.get("profile_id"),
                "score": round(score, 4), "explicitly_required": forced,
                "matched_keywords": sorted(task_terms & keywords),
                "matched_capabilities": sorted(task_terms & capabilities)
            })
    ranked.sort(key=lambda item: (-item["score"], item["name"].casefold()))
    selected = ranked if limit is None else ranked[:limit]
    return {
        "selected_engineers": selected,
        "candidate_count": len(ranked),
        "selection_status": "SELECTED" if selected else "NO_CONFIDENT_MATCH",
        "requires_governance_review": not bool(selected) or any(x["score"] < 0.15 for x in selected),
        "dispatch_status": "NOT DISPATCHED",
        "limitations": [
            "Ranking is advisory and does not prove role activation or real runtime dispatch.",
            "No fixed total-role cap is applied by default; Governance must retain every relevant candidate and resolve relevance from evidence.",
            "Governance must review dependencies, ownership and project context before dispatch.",
            "Always add independent QA roles when the task changes user-visible or production behavior."
        ]
    }
