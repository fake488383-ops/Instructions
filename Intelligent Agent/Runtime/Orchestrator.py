"""Intelligent Agent's operational cohort coordinator.

This module prepares and validates task dispatch. It does not spawn AI models:
the connected IDE client must provide independent parallel subagents. If that
capability is absent, the cohort is BLOCKED rather than silently serialized.
"""
from __future__ import annotations

import argparse
import json
from typing import Any

ENGINEERS = (
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
    "QA Automation Engineer", "QA Testing Engineer",
)
DOMAIN_ENGINEERS = ENGINEERS[:23]
DECISIONS = {"IMPLEMENT", "NO_ACTION_REQUIRED", "BLOCKED"}


def prepare_assessment_cohort(task_id: str, prompt: str, *, parallel_subagents_available: bool) -> dict[str, Any]:
    """Create one dispatch manifest for all 25 independent assessments."""
    if not task_id.strip() or not prompt.strip():
        raise ValueError("task_id and prompt are required.")
    members = [
        {
            "engineer": role,
            "instruction_path": f"Intelligent Agent/Engineer Team/{role}/Identity/Instruction.md",
            "decision_required": sorted(DECISIONS),
            "assessment_only": True,
            "file_changes_allowed": False,
        }
        for role in ENGINEERS
    ]
    if not parallel_subagents_available:
        return {
            "status": "BLOCKED",
            "task_id": task_id,
            "dispatch_mode": "PARALLEL_SUBAGENTS_REQUIRED",
            "reason": "The connected IDE client does not expose verified independent parallel subagent dispatch.",
            "required_engineer_count": len(ENGINEERS),
            "members": members,
            "implementation_allowed": False,
        }
    return {
        "status": "READY_TO_DISPATCH",
        "task_id": task_id,
        "dispatch_mode": "ONE_PARALLEL_25_ENGINEER_COHORT",
        "required_engineer_count": len(ENGINEERS),
        "members": members,
        "shared_task_prompt": prompt,
        "dispatch_instruction": "Dispatch all 25 members together as independent subagents. Collect all results before recording them in canonical order.",
        "implementation_allowed": False,
        "implementation_gate": "25/25 valid decisions, with no BLOCKED decision",
    }


def validate_assessment_cohort(task_id: str, reports: list[dict[str, Any]]) -> dict[str, Any]:
    """Validate all 25 independent results and derive the only permitted owners."""
    if not task_id.strip():
        raise ValueError("task_id is required.")
    by_role: dict[str, dict[str, Any]] = {}
    invalid: list[dict[str, str]] = []
    for report in reports:
        if not isinstance(report, dict):
            invalid.append({"engineer": "UNKNOWN", "reason": "Report must be an object."})
            continue
        role = report.get("engineer")
        if role not in ENGINEERS:
            invalid.append({"engineer": str(role), "reason": "Unknown Engineer role."})
            continue
        if role in by_role:
            invalid.append({"engineer": role, "reason": "Duplicate assessment report."})
            continue
        if report.get("task_id") != task_id:
            invalid.append({"engineer": role, "reason": "Task ID mismatch."})
            continue
        decision = str(report.get("decision", "")).upper()
        if decision not in DECISIONS:
            invalid.append({"engineer": role, "reason": "Decision must be IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED."})
            continue
        if not str(report.get("summary", "")).strip() or not str(report.get("evidence", "")).strip():
            invalid.append({"engineer": role, "reason": "A domain finding and evidence are required."})
            continue
        by_role[role] = {**report, "decision": decision}

    missing = [role for role in ENGINEERS if role not in by_role]
    blocked = [role for role in ENGINEERS if role in by_role and by_role[role]["decision"] == "BLOCKED"]
    owners = [role for role in DOMAIN_ENGINEERS
              if role in by_role and by_role[role]["decision"] == "IMPLEMENT"]
    complete = not missing and not invalid and not blocked
    return {
        "status": "READY_FOR_IMPLEMENTATION_ASSIGNMENT" if complete else
                  "WAITING_FOR_ASSESSMENTS" if missing else
                  "ASSESSMENT_BLOCKED" if blocked else "ASSESSMENT_INVALID",
        "task_id": task_id,
        "assessment_count": len(by_role),
        "required_assessment_count": len(ENGINEERS),
        "missing_assessments": missing,
        "invalid_assessments": invalid,
        "blocked_assessments": blocked,
        "assessment_decisions": {
            role: {
                "decision": by_role[role]["decision"],
                "summary": by_role[role]["summary"],
                "evidence": by_role[role]["evidence"],
            }
            for role in ENGINEERS if role in by_role
        },
        "implementation_owners": owners if complete else [],
        "implementation_allowed": complete,
        "qa_owners": ["QA Automation Engineer", "QA Testing Engineer"],
    }


def _main() -> None:
    parser = argparse.ArgumentParser(description="Prepare the Intelligent Agent 25-Engineer assessment cohort.")
    sub = parser.add_subparsers(dest="command", required=True)
    prepare = sub.add_parser("prepare")
    prepare.add_argument("--task-id", required=True)
    prepare.add_argument("--prompt", required=True)
    prepare.add_argument("--parallel-subagents", action="store_true")
    validate = sub.add_parser("validate")
    validate.add_argument("--task-id", required=True)
    validate.add_argument("--reports-file", required=True)
    args = parser.parse_args()
    if args.command == "prepare":
        result = prepare_assessment_cohort(
            args.task_id, args.prompt,
            parallel_subagents_available=args.parallel_subagents,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if result["status"] == "BLOCKED":
            raise SystemExit(2)
    elif args.command == "validate":
        reports_path = Path(args.reports_file).resolve()
        tasks_root = (Path(__file__).resolve().parents[1] / "runtime" / "tasks").resolve()
        if not reports_path.is_relative_to(tasks_root) or not reports_path.is_file():
            raise ValueError("Assessment report JSON must be an existing file inside Intelligent Agent/runtime/tasks/.")
        payload = json.loads(reports_path.read_text(encoding="utf-8"))
        reports = payload.get("reports") if isinstance(payload, dict) else payload
        if not isinstance(reports, list):
            raise ValueError("Assessment report file must contain a JSON list or an object with a reports list.")
        result = validate_assessment_cohort(args.task_id, reports)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not result["implementation_allowed"]:
            raise SystemExit(2)


if __name__ == "__main__":
    _main()
