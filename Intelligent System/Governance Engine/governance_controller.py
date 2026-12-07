"""Executable Governance completion evaluator.

This module evaluates persisted task records; it does not dispatch agents or claim
provider connectivity. Provider/session authenticity must be established by the
Connection Bridge before a handoff is recorded.
"""
from __future__ import annotations

from typing import Any


def evaluate_completion(
    task: dict[str, Any],
    *,
    acceptance_met: bool,
    acceptance_evidence: str,
    final_summary: str,
) -> dict[str, Any]:
    """Fail-closed evaluation of handoffs, QA, acceptance, defects and evidence."""
    blockers: list[str] = []
    if not acceptance_met:
        blockers.append("acceptance_criteria_not_met")
    if not acceptance_evidence.strip():
        blockers.append("acceptance_evidence_missing")
    if not final_summary.strip():
        blockers.append("final_summary_missing")

    selected = task.get("selected_engineers", [])
    handoffs = task.get("engineer_handoffs", {})
    if not isinstance(selected, list) or not selected:
        blockers.append("selected_engineers_missing")
    else:
        for name in selected:
            handoff = handoffs.get(name, {})
            if handoff.get("status") != "PASS":
                blockers.append(f"engineer_handoff_not_pass:{name}")
                continue
            execution_mode = str(handoff.get("execution_mode") or "native_subagent").casefold()
            if execution_mode == "native_subagent" and not str(handoff.get("session_id") or "").strip():
                blockers.append(f"provider_session_id_missing:{name}")
            elif execution_mode not in {"native_subagent", "same_session"}:
                blockers.append(f"invalid_execution_mode:{name}")
            if not str(handoff.get("evidence") or "").strip():
                blockers.append(f"handoff_evidence_missing:{name}")
            if not str(handoff.get("summary") or "").strip():
                blockers.append(f"handoff_summary_missing:{name}")

    required = task.get("required_gates", {})
    verifications = task.get("verifications", {})
    if not isinstance(required, dict) or not isinstance(verifications, dict):
        blockers.append("verification_records_invalid")
    else:
        for gate, is_required in required.items():
            if not is_required:
                continue
            result = verifications.get(gate, {})
            state = result.get("status")
            if state == "PASS":
                if not str(result.get("evidence") or "").strip():
                    blockers.append(f"gate_evidence_missing:{gate}")
                if not str(result.get("summary") or "").strip():
                    blockers.append(f"gate_summary_missing:{gate}")
            elif state == "NOT APPLICABLE":
                if not str(result.get("summary") or "").strip():
                    blockers.append(f"not_applicable_reason_missing:{gate}")
            else:
                blockers.append(f"required_gate_not_satisfied:{gate}:{state or 'NOT RECORDED'}")

    defects = task.get("defects", [])
    if not isinstance(defects, list):
        blockers.append("defect_ledger_invalid")
    else:
        for defect in defects:
            if not isinstance(defect, dict):
                blockers.append("defect_record_invalid")
                continue
            if str(defect.get("status", "OPEN")).upper() != "RESOLVED":
                blockers.append(f"unresolved_defect:{defect.get('defect_id', 'UNKNOWN')}")
                continue
            for key in ("fix_evidence", "manual_retest_evidence", "automated_retest_evidence"):
                if not str(defect.get(key) or "").strip():
                    blockers.append(f"defect_{key}_missing:{defect.get('defect_id', 'UNKNOWN')}")

    unresolved_blockers = task.get("unresolved_blockers", [])
    if unresolved_blockers:
        blockers.extend(
            f"unresolved_blocker:{item}" for item in unresolved_blockers
        )

    return {
        "status": "PASS" if not blockers else "BLOCKED",
        "blockers": blockers,
        "evaluated_engineers": len(selected) if isinstance(selected, list) else 0,
        "required_gates": [name for name, required_flag in required.items() if required_flag]
        if isinstance(required, dict) else [],
        "defects_checked": len(defects) if isinstance(defects, list) else 0,
        "policy": "fail_closed",
    }
