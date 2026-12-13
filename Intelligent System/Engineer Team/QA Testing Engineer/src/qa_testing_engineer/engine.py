"""Executable domain assessment engine for QA Testing Engineer."""
from __future__ import annotations
from dataclasses import asdict, dataclass
from typing import Iterable

ROLE = "QA Testing Engineer"
SIGNALS = ["manual test","user flow","ui","visual","layout","interaction","accessibility","acceptance criteria","exploratory","smoke test","usability"]
ACTIONS = ["Translate acceptance criteria into reproducible manual test scenarios.","Verify real user flows, visual behavior, keyboard interaction and error states in the running application.","Record environment, steps, expected result, actual result and reproducible defects."]
REQUIRED_EVIDENCE = ["functional_test_record","ui_manual_verification","defect_retest_record"]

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
