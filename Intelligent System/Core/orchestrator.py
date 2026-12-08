"""Task-scoped professional development workflow and specialist dependency planning."""
from __future__ import annotations

from typing import Any
import re


def _requires_manual_qa(task: dict[str, Any], qa_roles: list[dict[str, Any]]) -> bool:
    """Require real UI verification for user-visible changes, not backend-only work."""
    if any(str(item.get("owner", "")).strip().lower() == "qa engineer" for item in qa_roles):
        return True
    # Use the task's actual title/request. Default acceptance criteria include
    # a generic UI-verification sentence for every task and must not force UI QA.
    signals = " ".join([
        str(task.get("title", "")), str(task.get("request", "")),
    ]).lower()
    # Match UI/GUI as whole words: substring matching incorrectly treats
    # backend words such as "build" (which contains "ui") as visual work.
    user_visible_pattern = re.compile(
        r"\b(?:ui|gui|frontend|front-end|button|screen|page|layout|visual|voice|"
        r"microphone|conversation|user interface|website|web app|desktop app|"
        r"navigation|form|dialog)\b"
    )
    return bool(user_visible_pattern.search(signals))


def build_execution_plan(task: dict[str, Any]) -> dict[str, Any]:
    """Build a dependency-gated workflow; execution is performed by the connected host agent."""
    plan = task.get("specialist_plan") or {}
    roles = plan.get("roles", [])
    if plan.get("status") != "HOST_PLAN_SUBMITTED" or not isinstance(roles, list) or not roles:
        return {"status": "BLOCKED", "reason": "A host-reviewed specialist plan is required before execution."}

    role_by_id = {role.get("role_id"): role for role in roles if isinstance(role, dict)}
    if len(role_by_id) != len(roles):
        return {"status": "BLOCKED", "reason": "Specialist role entries must be valid and have unique role IDs."}
    order = plan.get("execution_order", list(role_by_id))
    if not isinstance(order, list) or set(order) != set(role_by_id) or len(order) != len(role_by_id):
        return {"status": "BLOCKED", "reason": "Specialist execution_order does not match the declared roles."}
    positions = {role_id: index for index, role_id in enumerate(order)}
    for role_id, role in role_by_id.items():
        dependencies = role.get("depends_on", [])
        if not isinstance(dependencies, list) or any(dep not in role_by_id for dep in dependencies):
            return {"status": "BLOCKED", "reason": f"Specialist {role_id} has an unknown dependency."}
        if any(positions[dep] >= positions[role_id] for dep in dependencies):
            return {"status": "BLOCKED", "reason": "Specialist execution_order is not dependency-safe."}

    actions: list[dict[str, Any]] = [
        {"action_id": "project-inspection", "kind": "project_inspection",
         "title": "Inspect project architecture, current behavior, constraints and relevant tests",
         "owner": "AI Agent", "depends_on": [], "required": True,
         "deliverables": ["project stack and entry points", "relevant files", "existing test/build commands", "constraints"]},
        {"action_id": "pre_change-baseline", "kind": "baseline",
         "title": "Capture the pre-change baseline and confirm the existing project builds/runs where possible",
         "owner": "AI Agent", "depends_on": ["project-inspection"], "required": True,
         "deliverables": ["baseline build/test result", "existing warnings/errors", "current UI or behavior evidence", "known pre-existing failures"]},
        {"action_id": "impact-analysis", "kind": "impact_analysis",
         "title": "Assess change impact, dependencies, regression risks and rollback scope",
         "owner": "AI Agent", "depends_on": ["pre_change-baseline"], "required": True,
         "deliverables": ["affected components", "compatibility risks", "regression targets", "minimal change boundary"]},
        {"action_id": "implementation-plan", "kind": "planning",
         "title": "Confirm architecture, acceptance criteria, toolchain, test strategy and specialist assignments",
         "owner": "AI Agent", "depends_on": ["impact-analysis"], "required": True,
         "deliverables": ["task-scoped plan", "acceptance criteria", "test matrix", "specialist handoff plan"]},
    ]
    role_action_ids = {role_id: "specialist-" + role_id for role_id in role_by_id}
    for role_id in order:
        role = role_by_id[role_id]
        dependencies = ["implementation-plan"] + [role_action_ids[dep] for dep in role.get("depends_on", [])]
        actions.append({
            "action_id": role_action_ids[role_id], "kind": "specialist_work",
            "title": role["title"] + ": " + "; ".join(role.get("responsibilities", [])),
            "owner": role["title"], "role_id": role_id,
            "depends_on": list(dict.fromkeys(dependencies)), "required": True,
            "rationale": role.get("rationale", ""),
            "dispatch_policy": "host_native_subagent_if_evidence_verified_else_sequential_host_agent",
            "handoff_contract": ["task request", "role responsibilities", "dependency outputs",
                                "acceptance criteria", "test obligations", "blockers"],
        })

    implementation_ids = [role_action_ids[x] for x in order]
    actions.extend([
        {"action_id": "implementation-review", "kind": "code_review",
         "title": "Review the complete diff for correctness, architecture, security, maintainability and unintended changes",
         "owner": "AI Agent", "depends_on": implementation_ids, "required": True,
         "deliverables": ["reviewed diff", "scope-creep check", "security and error-path review", "review findings or clean review evidence"]},
        {"action_id": "build-and-run", "kind": "build_and_run",
         "title": "Build and launch the actual project using its existing toolchain; inspect runtime output",
         "owner": "AI Agent", "depends_on": ["implementation-review"], "required": True,
         "deliverables": ["exact build command and exit code", "actual launch result", "runtime logs", "terminal output, IDE Problems and Debug Console diagnostics", "zero newly introduced errors and warnings or an explicit disposition for each"]},
        {"action_id": "automated-qa", "kind": "automated_qa",
         "title": "Run applicable unit, integration, API and component tests",
         "owner": "QA Automation Engineer", "depends_on": ["build-and-run"], "required": True,
         "deliverables": ["exact commands", "test counts", "failures", "logs and duration"]},
        {"action_id": "regression-qa", "kind": "regression_qa",
         "title": "Rerun existing tests and verify unaffected features against the pre-change baseline",
         "owner": "QA Automation Engineer", "depends_on": ["automated-qa"], "required": True,
         "deliverables": ["regression scope", "before/after comparison", "fresh test evidence"]},
    ])

    qa_roles = plan.get("qa_roles", [])
    manual_qa = _requires_manual_qa(task, qa_roles)
    final_dependency = "regression-qa"
    if manual_qa:
        actions.append({
            "action_id": "manual-qa", "kind": "manual_qa",
            "title": "Launch the real application and manually exercise affected user-visible workflows and error states",
            "owner": "QA Engineer", "depends_on": ["regression-qa"], "required": True,
            "deliverables": ["actual executable/build configuration", "user interaction steps", "expected/actual results", "fresh screenshots or logs where supported"],
        })
        final_dependency = "manual-qa"

    actions.extend([
        {"action_id": "acceptance-review", "kind": "acceptance_review",
         "title": "Verify every acceptance criterion against fresh implementation and QA evidence",
         "owner": "AI Agent", "depends_on": [final_dependency], "required": True,
         "deliverables": ["criterion-by-criterion result", "evidence references", "unresolved issues"]},
        {"action_id": "governance-gate", "kind": "governance",
         "title": "Evaluate all action results, test evidence, open defects and completion requirements",
         "owner": "Intelligent System Governance", "depends_on": ["acceptance-review"], "required": True},
    ])
    return {
        "status": "READY", "task_id": task.get("task_id"), "actions": actions,
        "manual_qa_required": manual_qa,
        "parallel_execution": "HOST_SUBAGENT_CAPABILITY_AND_DEPENDENCY_SAFETY_REQUIRED",
        "execution_policy": "Actions are dependency-gated. The connected host agent performs every action with its approved tools and reports actual evidence.",
        "quality_policy": [
            "Inspect and capture a baseline before editing; preserve existing behavior and make the smallest safe change.",
            "Review the diff before build/test; explain every unrelated change and revert accidental scope creep.",
            "Build and launch the real application where the host supports it; a successful build alone is not runtime verification.",
            "Run relevant automated tests and regression tests after implementation and after fixes.",
            "For user-visible changes, manually exercise the actual UI and relevant failure/permission states.",
            "Record exact commands, exit codes, environment, results and evidence; never invent a PASS.",
            "Inspect terminal output, IDE Problems and Debug Console; fix newly introduced errors and warnings, and distinguish pre-existing diagnostics using the baseline.",
            "Fix failures and rerun the failed check plus affected regression checks using fresh evidence.",
            "Keep pre-existing failures distinct from regressions introduced by this task.",
            "Any required unavailable check remains NOT VERIFIED and blocks completion.",
        ],
        "failure_policy": "A failed action returns to the host agent for repair and retest. Retry limits, unresolved defects and NOT VERIFIED results prevent false completion.",
    }
