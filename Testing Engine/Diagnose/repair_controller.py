"""Bounded, provider-neutral repair workflow policy for the Central Testing Engine.

This module coordinates state and safety decisions; specialist Engineers perform fixes
and QA roles independently verify them.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

FAILURE_CLASSES = {
    "PRODUCT_DEFECT", "TEST_DEFECT", "ENVIRONMENT_FAILURE",
    "TOOLCHAIN_FAILURE", "PROVIDER_FAILURE", "PERMISSION_BLOCK",
    "TIMEOUT", "UNKNOWN",
}
TERMINAL = {"CLOSED", "BLOCKED", "CANCELLED"}
ALLOWED = {
    "DETECTED": {"DIAGNOSING", "BLOCKED"},
    "DIAGNOSING": {"ASSIGNED", "BLOCKED"},
    "ASSIGNED": {"REPAIRING", "BLOCKED"},
    "REPAIRING": {"QA_RETEST", "DIAGNOSING", "BLOCKED", "CANCELLED"},
    "QA_RETEST": {"CLOSED", "DIAGNOSING", "BLOCKED"},
}


@dataclass
class RepairCase:
    case_id: str
    failure_class: str
    owner: str
    max_attempts: int = 3
    attempts: int = 0
    status: str = "DETECTED"
    root_cause: str = ""
    evidence: list[str] = field(default_factory=list)
    fix_evidence: list[str] = field(default_factory=list)
    qa_passed: bool = False
    regression_passed: bool = False
    lesson: dict[str, Any] | None = None

    def __post_init__(self) -> None:
        if not self.case_id.strip() or not self.owner.strip():
            raise ValueError("case_id and accountable owner are required")
        if self.failure_class not in FAILURE_CLASSES:
            raise ValueError("unsupported failure_class")
        if self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")

    def transition(self, target: str) -> None:
        if self.status in TERMINAL or target not in ALLOWED.get(self.status, set()):
            raise ValueError(f"invalid repair transition: {self.status} -> {target}")
        self.status = target

    def begin_attempt(self) -> int:
        if self.status != "REPAIRING":
            raise ValueError("repair attempt can start only in REPAIRING")
        if self.attempts >= self.max_attempts:
            self.status = "BLOCKED"
            raise RuntimeError("repair attempt budget exhausted")
        self.attempts += 1
        return self.attempts

    def request_retry(self) -> None:
        if self.status not in {"REPAIRING", "QA_RETEST"}:
            raise ValueError("retry is valid only after repair or QA retest")
        if self.attempts >= self.max_attempts:
            self.status = "BLOCKED"
        else:
            self.status = "DIAGNOSING"

    def close(self) -> None:
        if self.status != "QA_RETEST":
            raise ValueError("case can close only after QA retest")
        if not self.fix_evidence or not self.qa_passed or not self.regression_passed:
            raise ValueError("verified fix, QA retest and regression evidence are required")
        self.status = "CLOSED"

    def record_verified_lesson(self, *, root_cause: str, fix: str,
                               verification: str) -> None:
        if self.status != "CLOSED":
            raise ValueError("only a closed, verified case can produce a reusable lesson")
        if not all(x.strip() for x in (root_cause, fix, verification)):
            raise ValueError("lesson requires root cause, fix and verification")
        self.lesson = {
            "failure_class": self.failure_class,
            "owner": self.owner,
            "root_cause": root_cause,
            "fix": fix,
            "verification": verification,
            "verified": True,
        }


def classify_failure(*, permission=False, provider=False, timeout=False,
                     infrastructure=False, test_harness=False,
                     reproducible_product_failure=False) -> str:
    if permission:
        return "PERMISSION_BLOCK"
    if provider:
        return "PROVIDER_FAILURE"
    if timeout:
        return "TIMEOUT"
    if infrastructure:
        return "ENVIRONMENT_FAILURE"
    if test_harness:
        return "TEST_DEFECT"
    if reproducible_product_failure:
        return "PRODUCT_DEFECT"
    return "UNKNOWN"


def repair_is_authorized(action: str) -> bool:
    """Return False for actions requiring explicit authorization."""
    protected = {"secret_access", "privilege_escalation", "destructive_data_change",
                 "deployment", "irreversible_external_action"}
    return action not in protected
