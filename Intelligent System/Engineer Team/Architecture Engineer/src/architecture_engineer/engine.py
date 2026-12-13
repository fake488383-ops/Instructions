"""Executable domain assessment engine for Architecture Engineer.

This module performs a deterministic first-pass task assessment. It does not
claim to replace specialist judgment, execute arbitrary project changes, or
prove production readiness.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable

ROLE = "Architecture Engineer"
SIGNALS = ["design","component","dependency","interface","boundary","system","adr","scalability","coupling","modularity"]
ACTIONS = ["Map components, interfaces, dependencies and ownership boundaries.","Identify coupling, single points of failure and architectural risks.","Record a decision with alternatives and migration impact."]
REQUIRED_EVIDENCE = ["dependency_map","architecture_decision_record","interface_review"]


@dataclass(frozen=True)
class Assessment:
    engineer: str
    relevant: bool
    matched_signals: tuple[str, ...]
    recommended_actions: tuple[str, ...]
    required_evidence: tuple[str, ...]
    status: str
    limitations: tuple[str, ...]

    def to_dict(self) -> dict:
        result = asdict(self)
        for key in ("matched_signals", "recommended_actions", "required_evidence", "limitations"):
            result[key] = list(result[key])
        return result


def assess_task(task: str, changed_files: Iterable[str] = ()) -> Assessment:
    """Assess task text and changed paths for this Engineer's domain."""
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string")
    corpus = (task + " " + " ".join(str(p) for p in changed_files)).casefold()
    matches = tuple(signal for signal in SIGNALS if signal.casefold() in corpus)
    relevant = bool(matches)
    return Assessment(
        engineer=ROLE,
        relevant=relevant,
        matched_signals=matches,
        recommended_actions=tuple(ACTIONS if relevant else ()),
        required_evidence=tuple(REQUIRED_EVIDENCE if relevant else ()),
        status="REVIEW_REQUIRED" if relevant else "NO_DOMAIN_MATCH",
        limitations=(
            "Keyword matching is a triage aid, not a complete semantic analysis.",
            "No repository files are modified and no external tools are executed.",
            "A human or coordinating system must validate findings and evidence.",
        ),
    )


def verify_evidence(evidence: dict[str, bool]) -> dict:
    """Return a transparent evidence checklist; missing items never pass."""
    if not isinstance(evidence, dict):
        raise TypeError("evidence must be a mapping of evidence-name to boolean")
    normalized = {name: evidence.get(name) is True for name in REQUIRED_EVIDENCE}
    missing = [name for name, passed in normalized.items() if not passed]
    return {
        "engineer": ROLE,
        "status": "PASS" if not missing else "INCOMPLETE",
        "required": normalized,
        "missing": missing,
    }
