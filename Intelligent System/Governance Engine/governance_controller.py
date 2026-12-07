"""Executable Governance completion evaluator.

This module evaluates persisted task records; it does not dispatch agents or claim
provider connectivity. Provider/session authenticity must be established by the
Connection Bridge before a handoff is recorded.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
GATE_FILE = HERE / "completion_gate.json"


def evaluate_completion(
    task: dict[str, Any],
    *,
    acceptance_met: bool,
    final_summary: str,
) -> dict[str, Any]:
    """Fail-closed evaluation of handoffs, required gates and acceptance."""
    blockers: list[str] = []
    if not acceptance_met:
        blockers.append("acceptance_criteria_not_met")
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
            if not str(handoff.get("session_id") or "").strip():
                blockers.append(f"provider_session_id_missing:{name}")
            if not str(handoff.get("evidence") or "").strip():
                blockers.append(f"handoff_evidence_missing:{name}")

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

    return {
        "status": "PASS" if not blockers else "BLOCKED",
        "blockers": blockers,
        "evaluated_engineers": len(selected) if isinstance(selected, list) else 0,
        "required_gates": [name for name, required_flag in required.items() if required_flag]
        if isinstance(required, dict) else [],
        "policy": "fail_closed",
    }


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-json", required=True, help="Path to a JSON task record")
    parser.add_argument("--acceptance-met", action="store_true")
    parser.add_argument("--final-summary", default="")
    args = parser.parse_args()

    task_path = Path(args.task_json).expanduser().resolve()
    task = json.loads(task_path.read_text(encoding="utf-8"))
    result = evaluate_completion(
        task,
        acceptance_met=args.acceptance_met,
        final_summary=args.final_summary,
    )
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
