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
GOVERNANCE_ROOT = HERE.parents[1]
DEFAULT_PROJECT_ROOT = HERE.parents[2]
ENGINEERS_ROOT = DEFAULT_PROJECT_ROOT / "Engineering Team"
for import_root in (ENGINEERS_ROOT, GOVERNANCE_ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))
from defect_route import classify
from role_index import build_role_index
from project_index import build_project_index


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
    root = Path(project_root or DEFAULT_PROJECT_ROOT).expanduser().resolve()
    cache_path = root / "Governance Engine" / "Data" / ".cache" / "role_index.json"
    role_index = build_role_index(ENGINEERS_ROOT, cache_path=cache_path, expected_count=35)
    project_index = build_project_index(root, cache_path=root / "Governance Engine" / "Data" / ".cache" / "project_index.json")

    roles_root = ENGINEERS_ROOT
    routing = classify(task, roles_root)
    selected = list(routing["selected_engineers"])
    task_lower = task.lower()
    documentation_only = (
        bool(re.search(r"\b(documentation|docs|readme|markdown|typo|spelling)\b", task_lower))
        and not bool(re.search(
            r"\b(implement|code|bug|fix|feature|runtime|build|test|refactor|api|ui|frontend|backend|database|integration|deploy|release)\b",
            task_lower,
        ))
    )
    profile_matches = []
    for role in role_index["roles"]:
        keywords = role.get("task_keywords", [])
        hits = [word for word in keywords if isinstance(word, str) and word.strip() and word.lower() in task_lower]
        if hits:
            profile_matches.append({"engineer": role["name"], "matched_keywords": hits})
            if role["name"] not in selected:
                selected.append(role["name"])

    if documentation_only:
        selected = [name for name in selected if name not in {"QA Testing Engineer", "QA Automation Engineer"}]
    else:
        if "QA Testing Engineer" not in selected:
            selected.append("QA Testing Engineer")
        if "QA Automation Engineer" not in selected:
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
        {"phase": 2, "name": "Engineer Responsibility Assessment", "outputs": ["all 35 capability profiles evaluated by Governance", "selected Engineer activation roster", "domain ownership", "task-specific responsibility checklists", "handoff dependencies"]},
        {"phase": 3, "name": "Coordination and Progress Observation", "outputs": ["change observations", "scope checks", "progress events", "dependency and conflict alerts"]},
        {"phase": 4, "name": "Risk-Based Verification", "outputs": ["selected test categories", "self-check evidence", "independent QA findings", "defect and retest records"]},
        {"phase": 5, "name": "Evidence-Based Completion Report", "outputs": ["changed-file inventory", "commands and tests actually run", "build/runtime status", "open risks and blocked checks", "completion decision"]},
    ]
    qa_discovery = None
    qa_discovery_error = None
    if not documentation_only:
        discovery_path = ENGINEERS_ROOT / "QA Testing Engineer" / "qa_scope_discovery.py"
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("qa_scope_discovery", discovery_path)
            if spec is None or spec.loader is None:
                raise RuntimeError("Unable to load QA scope discovery utility")
            discovery_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(discovery_module)
            qa_discovery = discovery_module.discover_test_scope(
                root, task_description=task
            )
        except Exception as exc:
            qa_discovery_error = f"{type(exc).__name__}: {exc}"
            qa_discovery = {
                "status": "BLOCKED",
                "reason": qa_discovery_error,
                "scope_mode": "UNKNOWN",
                "limitations": ["Automatic QA discovery failed; do not narrow regression based on missing discovery."],
            }

    if qa_discovery is not None:
        phases[3]["outputs"].append("automatically discovered project-specific QA scope")
    context = _project_context(root)
    if not context["profile_used"]:
        context["technology_detection"] = project_index.get("technology_detection")
        context["technology_detection_performed"] = project_index.get("technology_detection") is not None
        context["technology_detection_required"] = not context["technology_detection_performed"]
    return {
        "schema_version": 2,
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "task": task,
        "project_context": context,
        "project_profile_path": context.get("profile_path"),
        "workflow": phases,
        "engineer_count_discovered": len(engineers),
        "governance_role_selection": {
            "authority": "GOVERNANCE_ENGINE",
            "mode": "EVALUATE_ALL_PROFILES_ACTIVATE_RELEVANT_ONLY",
            "profiles_evaluated": role_index["engineer_count"],
            "expected_profiles": 35,
            "selected_engineers": [
                {
                    "sequence": index + 1,
                    "engineer": name,
                    "activation": "REQUIRED_REAL_PROVIDER_DISPATCH",
                    "implementation": "ONLY_WITHIN_ASSIGNED_DOMAIN",
                }
                for index, name in enumerate(selected)
            ],
            "non_selected_roles": [
                role["name"] for role in role_index["roles"]
                if role["name"] not in selected
            ],
            "selection_rule": "Governance evaluates all 35 capability profiles against task scope, project context, dependencies and risk; it alone approves and activates relevant Engineers. Non-selected roles receive no runtime session for routine tasks.",
            "serial_rule": "Dispatch selected Engineers serially by default; parallelize only independent assignments with isolated ownership and verified host support.",
            "full_team_audit": "All 35 real assessment sessions are reserved for explicit full-team audit or a defined one-time readiness check.",
            "runtime_note": "This planner evaluates profiles and prepares the roster only. The active host adapter must perform real dispatch and verify each selected session and output.",
        },
        "all_role_profiles_available": len(engineers) == 35 and role_index["engineer_count"] == 35,
        "project_index": {
            "cache_status": project_index["cache_status"],
            "file_count": project_index["file_count"],
            "directory_count": project_index["directory_count"],
            "added_count": len(project_index["changes"]["added"]),
            "changed_count": len(project_index["changes"]["changed"]),
            "removed_count": len(project_index["changes"]["removed"]),
            "scan_truncated": project_index["scan_truncated"],
            "technology_detection_performed": project_index.get("technology_detection") is not None,
        },
        "role_index": {
            "cache_status": role_index["cache_status"],
            "refreshed_roles": role_index["refreshed_roles"],
            "engineer_count": role_index["engineer_count"],
            "cache_path": str(cache_path),
            "full_charters_loaded_only_for_selected_roles": True,
        },
        "profile_keyword_matches": profile_matches,
        "documentation_only": documentation_only,
        "execution_policy": {
            "default_mode": "SERIAL",
            "assessment_mode": "GOVERNANCE_PROFILE_EVALUATION_SELECTIVE_REAL_DISPATCH",
            "implementation_mode": "GOVERNANCE_SELECTED_RELEVANT_ENGINEERS_ONLY",
            "parallel_allowed_only_when": [
                "work items are independent",
                "file ownership is isolated",
                "interfaces and dependencies are clear",
                "the active host has verified parallel-session support",
            ],
            "handoff_rule": "Each Engineer completes its owned work and self-check before the next dependent Engineer is activated.",
            "qa_sequence": [] if documentation_only else ["QA Testing Engineer", "QA Automation Engineer"],
        },
        "selected_engineers": selected,
        "responsibility_assessment": responsibilities,
        "qa_discovery": qa_discovery,
        "qa_discovery_error": qa_discovery_error,
        "routing": routing,
        "mandatory_roles": (
            {} if documentation_only else {
                "QA Testing Engineer": "independent functional/integration/regression verification",
                "QA Automation Engineer": "repeatable automated checks when suitable",
            }
        ),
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
