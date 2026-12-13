"""Executable domain assessment engine for QA Automation Engineer."""
from __future__ import annotations
from dataclasses import asdict, dataclass
from typing import Iterable

ROLE = "QA Automation Engineer"
SIGNALS = ["automated test","pytest","unittest","playwright","selenium","test automation","regression","coverage","lint","static analysis","ci pipeline"]
ACTIONS = ["Discover the existing test framework and reusable fixtures before adding dependencies.","Create or improve repeatable unit, integration, API and UI automation for the changed behavior.","Add deterministic regression checks and machine-readable test results."]
REQUIRED_EVIDENCE = ["automated_test_run","regression_result","coverage_or_static_check"]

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
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string")
    corpus = (task + " " + " ".join(str(path) for path in changed_files)).casefold()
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
            "Signal matching is a triage aid, not a complete semantic test or actual QA execution.",
            "No application is launched and no test suite or manual UI interaction is performed by this module.",
            "A coordinating agent must run the actual tests and attach real evidence."
        ),
    )

def verify_evidence(evidence: dict[str, bool]) -> dict:
    if not isinstance(evidence, dict):
        raise TypeError("evidence must be a mapping of evidence-name to boolean")
    normalized = {name: evidence.get(name) is True for name in REQUIRED_EVIDENCE}
    missing = [name for name, passed in normalized.items() if not passed]
    return {"engineer": ROLE, "status": "PASS" if not missing else "INCOMPLETE",
            "required": normalized, "missing": missing}
