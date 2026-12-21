"""Brain-owned continuous recovery lifecycle.

The Intelligent Brain owns diagnosis, decisions, recovery state and closure.
The connected IDE AI Agent executes each authorized action and returns evidence.
The MCP Server remains a passive transport/evidence gateway.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

BRAIN_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE = BRAIN_ROOT / "runtime" / "recovery" / "autonomous_recovery_state.json"
ACTIONS = {
    "DETECTED": "DIAGNOSE_ROOT_CAUSE",
    "DIAGNOSED": "PLAN_REPAIR",
    "PLANNED": "EXECUTE_REPAIR",
    "REPAIRED": "RUN_FOCUSED_AND_REGRESSION_TESTS",
    "TESTS_PASSED": "RUN_INDEPENDENT_QA",
    "QA_PASSED": "BRAIN_FINAL_AUDIT",
}
TERMINAL = {"COMPLETE", "HARD_BLOCKED", "REQUIRES_AUTHORITY"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _atomic_write(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


class AutonomousRecoveryController:
    """Persistent, evidence-gated recovery state machine owned by Intelligent Brain."""

    def __init__(self, state_path: str | Path | None = None, max_attempts: int = 5) -> None:
        self.state_path = Path(state_path) if state_path else DEFAULT_STATE
        self.max_attempts = max(1, int(max_attempts))

    def _load(self) -> dict[str, Any]:
        try:
            state = json.loads(self.state_path.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            state = {}
        if not isinstance(state, dict) or not isinstance(state.get("cases"), dict):
            return {"schema_version": 1, "cases": {}, "updated_at": _now()}
        return state

    def _save(self, state: dict[str, Any]) -> None:
        state["updated_at"] = _now()
        _atomic_write(self.state_path, state)

    def start_case(self, failure: str, scope: str = "INTELLIGENT_AGENT_FRAMEWORK",
                   evidence: list[str] | None = None) -> dict[str, Any]:
        if not isinstance(failure, str) or not failure.strip():
            raise ValueError("A concrete failure description is required.")
        if not isinstance(scope, str) or not scope.strip():
            raise ValueError("A recovery scope is required.")
        if evidence is not None and (not isinstance(evidence, list) or
                                     not all(isinstance(x, str) and x.strip() for x in evidence)):
            raise ValueError("Evidence must be a list of non-empty strings.")
        state = self._load()
        # Reuse the active case for the same failure so repeated dispatcher calls resume,
        # rather than creating duplicate recovery tasks.
        for existing_id, existing in state["cases"].items():
            if (isinstance(existing, dict) and existing.get("failure") == failure.strip()
                    and existing.get("scope") == scope.strip()
                    and existing.get("phase") not in TERMINAL):
                return {"status": "RECOVERY_CASE_RESUMED", "case": existing,
                        "next_action": self.next_action(existing_id)}
        case_id = "REC-" + uuid4().hex[:12].upper()
        case = {
            "case_id": case_id, "owner": "Intelligent Brain",
            "executor": "Connected IDE AI Agent through authorized host capabilities",
            "gateway": "MCP Server (passive transport only)",
            "failure": failure.strip(), "scope": scope.strip(),
            "initial_evidence": evidence or [], "phase": "DETECTED",
            "attempts": [], "created_at": _now(), "updated_at": _now(),
            "max_attempts": self.max_attempts,
        }
        state["cases"][case_id] = case
        self._save(state)
        return {"status": "RECOVERY_CASE_OPENED", "case": case,
                "next_action": self.next_action(case_id)}

    def next_action(self, case_id: str, available_executor: bool = True) -> dict[str, Any]:
        state = self._load()
        case = state["cases"].get(case_id)
        if not isinstance(case, dict):
            raise KeyError("Unknown recovery case: " + case_id)
        phase = case["phase"]
        if phase in TERMINAL:
            return {"state": phase, "case_id": case_id, "owner": "Intelligent Brain"}
        action = ACTIONS.get(phase)
        if not action:
            return {"state": "RECOVERY_STATE_INVALID", "case_id": case_id,
                    "owner": "Intelligent Brain", "phase": phase}
        if not available_executor:
            return {
                "state": "WAITING_FOR_EXECUTOR_CAPABILITY", "case_id": case_id,
                "owner": "Intelligent Brain", "executor": case["executor"],
                "required_action": action,
                "reason": "The Brain has selected the next recovery action, but no authorized connected IDE execution capability is currently exposed.",
                "checkpoint_persisted": True, "resume_same_case": True,
            }
        return {
            "state": "ACTION_REQUIRED", "case_id": case_id, "owner": "Intelligent Brain",
            "executor": case["executor"], "operation": action, "phase": phase,
            "failure": case["failure"], "scope": case["scope"],
            "prior_attempts": case["attempts"],
            "instructions": self._instructions(action),
            "evidence_required": self._evidence_required(action),
            "then": "Execute this action through the connected IDE host, record its real result with record_result, then request next_action for the same case. Never report completion without fresh evidence.",
        }

    def _instructions(self, action: str) -> list[str]:
        common = ["Keep AGENTS.md unchanged.", "Keep all changes within the authorized project/managed scope.",
                  "Capture actual commands, exit codes, changed paths and outputs."]
        specific = {
            "DIAGNOSE_ROOT_CAUSE": ["Inspect the failure and relevant source/tests.", "Identify the exact root cause and owning component; distinguish code defects from missing host capabilities."],
            "PLAN_REPAIR": ["Choose the smallest reversible repair.", "List exact affected files, implementation steps, focused tests and rollback reference."],
            "EXECUTE_REPAIR": ["Apply the approved in-scope repair through the connected IDE agent.", "Do not weaken/delete assertions or bypass governance."],
            "RUN_FOCUSED_AND_REGRESSION_TESTS": ["Run focused tests first, then relevant regression tests.", "If tests fail, submit fresh failure evidence; Brain will reopen diagnosis with a changed strategy."],
            "RUN_INDEPENDENT_QA": ["Have QA Automation and QA Testing independently verify the repair as applicable.", "Record actual test results and evidence."],
            "BRAIN_FINAL_AUDIT": ["Re-read all recovery evidence and verify scope, tests, QA and rollback.", "Close only if all required gates are PASS."],
        }
        return common + specific[action]

    def _evidence_required(self, action: str) -> list[str]:
        return {
            "DIAGNOSE_ROOT_CAUSE": ["root_cause", "owner", "diagnostic_evidence"],
            "PLAN_REPAIR": ["repair_plan", "affected_paths", "rollback_ref"],
            "EXECUTE_REPAIR": ["changed_paths", "execution_evidence", "rollback_ref"],
            "RUN_FOCUSED_AND_REGRESSION_TESTS": ["focused_tests", "regression_tests"],
            "RUN_INDEPENDENT_QA": ["qa_automation", "qa_testing"],
            "BRAIN_FINAL_AUDIT": ["audit_evidence", "all_gates_passed"],
        }[action]

    def record_result(self, case_id: str, action: str, strategy_fingerprint: str,
                      status: str, evidence: str, details: dict[str, Any] | None = None) -> dict[str, Any]:
        if not all(isinstance(x, str) and x.strip() for x in
                   (case_id, action, strategy_fingerprint, status, evidence)):
            raise ValueError("case_id, action, strategy_fingerprint, status and evidence are required.")
        normalized = status.upper().strip()
        if normalized not in {"PASS", "FAIL", "BLOCKED"}:
            raise ValueError("status must be PASS, FAIL or BLOCKED.")
        state = self._load()
        case = state["cases"].get(case_id)
        if not isinstance(case, dict):
            raise KeyError("Unknown recovery case: " + case_id)
        expected = ACTIONS.get(case["phase"])
        if action != expected:
            raise ValueError(f"Action does not match current Brain phase; expected {expected}.")
        details = details or {}
        history = case["attempts"]
        if normalized != "PASS" and history:
            previous = history[-1]
            if previous.get("action") == action and previous.get("strategy_fingerprint") == strategy_fingerprint:
                return {"status": "STRATEGY_CHANGE_REQUIRED", "case_id": case_id,
                        "reason": "Same failed strategy cannot be replayed. Brain must use fresh diagnosis and a materially different strategy.",
                        "new_attempt_recorded": False}
        attempts_for_action = [x for x in history if x.get("action") == action]
        if len(attempts_for_action) >= self.max_attempts:
            case["phase"] = "REQUIRES_AUTHORITY"
            case["terminal_reason"] = "Recovery attempt limit reached; further action requires a new evidence-backed strategy or external intervention."
            self._save(state)
            return {"status": "REQUIRES_AUTHORITY", "case_id": case_id,
                    "reason": case["terminal_reason"]}
        entry = {"attempt": len(history) + 1, "action": action,
                 "strategy_fingerprint": strategy_fingerprint, "status": normalized,
                 "evidence": evidence, "details": details, "recorded_at": _now()}
        history.append(entry)
        if normalized == "BLOCKED":
            blocker_type = str(details.get("blocker_type", "")).upper()
            hard = details.get("hard_blocker") is True and blocker_type in {
                "AUTHORITY", "CREDENTIAL", "PERMISSION", "HOST_CAPABILITY",
                "HARDWARE", "EXTERNAL_SERVICE", "SAFETY"}
            case["phase"] = "HARD_BLOCKED" if hard else "DETECTED"
            case["terminal_reason"] = details.get("reason", evidence)
        elif normalized == "FAIL":
            # A failure always returns to diagnosis; Brain must generate a changed strategy.
            case["phase"] = "DETECTED"
            case["last_failure"] = {"action": action, "evidence": evidence}
        else:
            transitions = {
                "DIAGNOSE_ROOT_CAUSE": ("DIAGNOSED", ("root_cause", "owner", "diagnostic_evidence")),
                "PLAN_REPAIR": ("PLANNED", ("repair_plan", "affected_paths", "rollback_ref")),
                "EXECUTE_REPAIR": ("REPAIRED", ("execution_evidence", "rollback_ref")),
                "RUN_FOCUSED_AND_REGRESSION_TESTS": ("TESTS_PASSED", ("focused_tests", "regression_tests")),
                "RUN_INDEPENDENT_QA": ("QA_PASSED", ("qa_automation", "qa_testing")),
                "BRAIN_FINAL_AUDIT": ("COMPLETE", ("audit_evidence", "all_gates_passed")),
            }
            next_phase, required = transitions[action]
            missing = [key for key in required if key not in details or details[key] in (None, "", [], False)]
            if missing:
                history.pop()
                return {"status": "INVALID_EVIDENCE", "case_id": case_id,
                        "missing_details": missing, "phase_unchanged": True}
            if action == "BRAIN_FINAL_AUDIT" and details.get("all_gates_passed") is not True:
                history.pop()
                return {"status": "INVALID_EVIDENCE", "case_id": case_id,
                        "reason": "Brain final audit requires all_gates_passed=true."}
            case["phase"] = next_phase
        case["updated_at"] = _now()
        self._save(state)
        return {"status": "RECOVERY_" + case["phase"], "case_id": case_id,
                "phase": case["phase"], "recorded_attempt": entry,
                "next_action": self.next_action(case_id)}

    def get_case(self, case_id: str) -> dict[str, Any]:
        case = self._load()["cases"].get(case_id)
        if not isinstance(case, dict):
            raise KeyError("Unknown recovery case: " + case_id)
        return {"status": case["phase"], "case": case}
