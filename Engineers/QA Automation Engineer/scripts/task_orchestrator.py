"""Five-phase, evidence-oriented task planning for the existing 35 Engineer framework.

This module prepares recommendations and plans. It does not autonomously edit
project files, run arbitrary commands, approve destructive actions, or bypass
the user's configured coding-agent permissions.
"""
from __future__ import annotations
import argparse, json, re, time
from pathlib import Path
from typing import Any
import sys

HERE = Path(__file__).resolve()
ENGINEERS_ROOT = HERE.parents[2]
PROJECT_PROFILE_PATH = ENGINEERS_ROOT / "PROJECT_PROFILE.json"
if str(ENGINEERS_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINEERS_ROOT))
from defect_route import classify

def discover_engineers() -> list[dict[str, str]]:
    found = []
    for folder in sorted(ENGINEERS_ROOT.iterdir()):
        charter = folder / "ENGINEER.md"
        if folder.is_dir() and charter.is_file():
            found.append({"name": folder.name, "charter": str(charter), "content": charter.read_text(encoding="utf-8")})
    return found

def build_task_plan(task: str) -> dict[str, Any]:
    if not task.strip():
        raise ValueError("Task description must not be empty")
    engineers = discover_engineers()
    if not PROJECT_PROFILE_PATH.is_file():
        raise FileNotFoundError(f"Canonical project profile missing: {PROJECT_PROFILE_PATH}")
    project_context = json.loads(PROJECT_PROFILE_PATH.read_text(encoding="utf-8"))
    roles_root = ENGINEERS_ROOT
    routing = classify(task, roles_root)
    selected = routing["selected_engineers"]
    selected_docs = [e for e in engineers if e["name"] in selected]
    responsibilities = {}
    for engineer in selected_docs:
        content = engineer["content"]
        headings = re.findall(r"^## .+$", content, flags=re.MULTILINE)
        responsibilities[engineer["name"]] = {
            "charter": engineer["charter"],
            "available_sections": headings,
            "must_derive_task_specific_checklist": True,
            "instruction": "Read the complete charter and derive all applicable duties; headings are not an exhaustive checklist."
        }
    phases = [
        {"phase": 1, "name": "Task Analysis and Decomposition", "outputs": ["task summary", "acceptance criteria", "scope and constraints", "dependencies", "risk assumptions"]},
        {"phase": 2, "name": "Engineer Responsibility Assessment", "outputs": ["relevant Engineer candidates", "domain ownership", "task-specific responsibility checklists", "handoff dependencies"]},
        {"phase": 3, "name": "Continuous Monitoring and Coordination", "outputs": ["change observations", "scope checks", "progress events", "dependency and conflict alerts"]},
        {"phase": 4, "name": "Risk-Based Verification", "outputs": ["selected test categories", "self-check evidence", "independent QA findings", "defect and retest records"]},
        {"phase": 5, "name": "Evidence-Based Completion Report", "outputs": ["changed-file inventory", "commands and tests actually run", "build/runtime status", "open risks and blocked checks", "completion decision"]}
    ]
    return {"schema_version": 1, "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "task": task, "project_context": project_context, "project_profile_path": str(PROJECT_PROFILE_PATH),
            "workflow": phases, "engineer_count_discovered": len(engineers),
            "selected_engineers": selected, "responsibility_assessment": responsibilities,
            "routing": routing, "mandatory_roles": {"QA Testing Engineer": "independent functional/integration/regression verification", "QA Automation Engineer": "repeatable automated checks when suitable"},
            "safety": {"plan_only": True, "no_file_mutations": True, "no_arbitrary_shell_execution": True,
                       "destructive_actions_require_explicit_authorization": True,
                       "unavailable_tests_must_be_reported_blocked": True}}

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task")
    parser.add_argument("--output")
    args = parser.parse_args()
    try:
        plan = build_task_plan(args.task)
        rendered = json.dumps(plan, indent=2)
        if args.output: Path(args.output).write_text(rendered + "\n", encoding="utf-8")
        print(rendered); return 0
    except Exception as exc:
        print(f"ERROR: {exc}"); return 2

if __name__ == "__main__":
    raise SystemExit(main())
