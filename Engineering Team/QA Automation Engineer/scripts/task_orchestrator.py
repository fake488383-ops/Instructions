"""Five-phase, evidence-oriented planning for the portable 35-Engineer framework.

This module prepares plans only. It does not dispatch agents, edit project files,
run arbitrary commands, approve destructive actions, or bypass host permissions.
"""
from __future__ import annotations
import argparse
import json
import re
import time
from pathlib import Path
from typing import Any
import sys

HERE = Path(__file__).resolve()
ENGINEERS_ROOT = HERE.parents[2]
DEFAULT_PROJECT_ROOT = ENGINEERS_ROOT.parent
if str(ENGINEERS_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINEERS_ROOT))
from defect_route import classify


def discover_engineers() -> list[dict[str, str]]:
    """Discover the canonical roles without loading every full Engineer charter."""
    found = []
    for folder in sorted(ENGINEERS_ROOT.iterdir()):
        charter = folder / "ENGINEER.md"
        capability = folder / "CAPABILITY_PROFILE.json"
        if folder.is_dir() and charter.is_file() and capability.is_file():
            found.append({
                "name": folder.name,
                "charter": str(charter),
                "capability_profile": str(capability),
            })
    return found


def _project_context(project_root: str | Path) -> dict[str, Any]:
    root = Path(project_root).expanduser().resolve()
    profile_path = root / "Engineering Team" / "PROJECT_PROFILE.json"
    context: dict[str, Any] = {
        "project_root": str(root),
        "profile_status": "NOT PRESENT",
        "profile_used": False,
        "technology_detection_required": True,
    }
    if not profile_path.is_file():
        return context
    try:
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        context["profile_status"] = f"INVALID: {exc}"
        return context

    project = profile.get("project", {}) if isinstance(profile, dict) else {}
    markers = project.get("root_markers", []) if isinstance(project, dict) else []
    if not isinstance(markers, list) or not markers or not all(
        isinstance(marker, str) and marker.strip() and (root / marker).exists()
        for marker in markers
    ):
        context["profile_status"] = "IGNORED: project identity markers are absent or do not match"
        return context

    context.update({
        "profile_status": "VERIFIED",
        "profile_used": True,
        "profile_path": str(profile_path),
        "profile": profile,
        "technology_detection_required": False,
    })
    return context


def build_task_plan(task: str, project_root: str | Path | None = None) -> dict[str, Any]:
    if not isinstance(task, str) or not task.strip():
        raise ValueError("Task description must not be empty")
    engineers = discover_engineers()
    roles_root = ENGINEERS_ROOT
    routing = classify(task, roles_root)
    selected = list(routing["selected_engineers"])

    meaningful_change = True
    if "QA Testing Engineer" not in selected:
        selected.append("QA Testing Engineer")
    if meaningful_change and "QA Automation Engineer" not in selected:
        selected.append("QA Automation Engineer")

    selected_docs = [e for e in engineers if e["name"] in selected]
    responsibilities = {}
    for engineer in selected_docs:
        content = Path(engineer["charter"]).read_text(encoding="utf-8")
        headings = re.findall(r"^## .+$", content, flags=re.MULTILINE)
        responsibilities[engineer["name"]] = {
            "charter": engineer["charter"],
            "available_sections": headings,
            "must_derive_task_specific_checklist": True,
            "instruction": "Read the complete charter and derive all applicable duties; headings are not an exhaustive checklist.",
        }

    phases = [
        {"phase": 1, "name": "Task Analysis and Decomposition", "outputs": ["task summary", "acceptance criteria", "scope and constraints", "dependencies", "risk assumptions"]},
        {"phase": 2, "name": "Engineer Responsibility Assessment", "outputs": ["all 35 role candidates assessed", "relevant Engineer candidates", "domain ownership", "task-specific responsibility checklists", "handoff dependencies"]},
        {"phase": 3, "name": "Coordination and Progress Observation", "outputs": ["change observations", "scope checks", "progress events", "dependency and conflict alerts"]},
        {"phase": 4, "name": "Risk-Based Verification", "outputs": ["selected test categories", "self-check evidence", "independent QA findings", "defect and retest records"]},
        {"phase": 5, "name": "Evidence-Based Completion Report", "outputs": ["changed-file inventory", "commands and tests actually run", "build/runtime status", "open risks and blocked checks", "completion decision"]},
    ]
    root = project_root or DEFAULT_PROJECT_ROOT
    context = _project_context(root)
    return {
        "schema_version": 2,
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "task": task,
        "project_context": context,
        "project_profile_path": context.get("profile_path"),
        "workflow": phases,
        "engineer_count_discovered": len(engineers),
        "all_roles_assessed_via_registry": len(engineers) == 35,
        "selected_engineers": selected,
        "responsibility_assessment": responsibilities,
        "routing": routing,
        "mandatory_roles": {
            "QA Testing Engineer": "independent functional/integration/regression verification",
            "QA Automation Engineer": "repeatable automated checks when suitable",
        },
        "execution_boundary": {
            "plan_only": True,
            "provider_dispatch": "requires a separately verified active-host adapter",
            "live_execution_claimed": False,
        },
        "safety": {
            "no_file_mutations": True,
            "no_arbitrary_shell_execution": True,
            "destructive_actions_require_explicit_authorization": True,
            "unavailable_tests_must_be_reported_blocked": True,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task")
    parser.add_argument("--project-root", default=str(DEFAULT_PROJECT_ROOT))
    parser.add_argument("--output")
    args = parser.parse_args()
    try:
        plan = build_task_plan(args.task, args.project_root)
        rendered = json.dumps(plan, indent=2)
        if args.output:
            Path(args.output).write_text(rendered + "\n", encoding="utf-8")
        print(rendered)
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
