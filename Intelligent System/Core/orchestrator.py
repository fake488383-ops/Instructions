"""Task-scoped development orchestration and specialist dependency planning."""
from __future__ import annotations

from typing import Any


def build_execution_plan(task: dict[str, Any]) -> dict[str, Any]:
    """Build a dependency-aware plan; parallel dispatch requires verified host support."""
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
    role_action_ids = {role_id: "specialist-" + role_id for role_id in role_by_id}
    actions: list[dict[str, Any]] = [
        {"action_id": "project-inspection", "kind": "project_inspection",
         "title": "Inspect project structure, stack, existing behavior and constraints",
         "owner": "AI Agent", "depends_on": [], "required": True},
        {"action_id": "implementation-plan", "kind": "planning",
         "title": "Confirm architecture, acceptance criteria, toolchain and specialist assignments",
         "owner": "AI Agent", "depends_on": ["project-inspection"], "required": True},
    ]
    for role_id in order:
        role = role_by_id[role_id]
        dependencies = ["implementation-plan"] + [
            role_action_ids[dep] for dep in role.get("depends_on", [])
        ]
        actions.append({
            "action_id": role_action_ids[role_id], "kind": "specialist_work",
            "title": role["title"] + ": " + "; ".join(role.get("responsibilities", [])),
            "owner": role["title"], "role_id": role_id,
            "depends_on": list(dict.fromkeys(dependencies)), "required": True,
            "rationale": role.get("rationale", ""),
            "dispatch_policy": "host_native_subagent_if_evidence_verified_else_sequential_host_agent",
            "handoff_contract": ["task request", "role responsibilities", "dependency outputs",
                                "acceptance criteria", "required test evidence", "blockers"],
        })
    implementation_ids = [role_action_ids[x] for x in order]
    actions.extend([
        {"action_id": "build-and-run", "kind": "build_and_run",
         "title": "Build and launch the actual project using its existing toolchain",
         "owner": "AI Agent", "depends_on": implementation_ids, "required": True},
        {"action_id": "automated-qa", "kind": "automated_qa",
         "title": "Run applicable automated, integration and regression tests",
         "owner": "QA Automation Engineer", "depends_on": ["build-and-run"], "required": True},
    ])
    qa_roles = plan.get("qa_roles", [])
    final_dependency = "automated-qa"
    if qa_roles:
        actions.append({"action_id": "manual-qa", "kind": "manual_qa",
            "title": "Manually verify real user-visible behavior where applicable",
            "owner": "QA Engineer", "depends_on": ["automated-qa"], "required": True})
        final_dependency = "manual-qa"
    actions.extend([
        {"action_id": "acceptance-review", "kind": "acceptance_review",
         "title": "Verify every user acceptance criterion against evidence",
         "owner": "AI Agent", "depends_on": [final_dependency], "required": True},
        {"action_id": "governance-gate", "kind": "governance",
         "title": "Evaluate evidence, failures, warnings and completion status",
         "owner": "Intelligent System Governance", "depends_on": ["acceptance-review"], "required": True},
    ])
    return {
        "status": "READY", "task_id": task.get("task_id"), "actions": actions,
        "parallel_execution": "HOST_SUBAGENT_CAPABILITY_AND_DEPENDENCY_SAFETY_REQUIRED",
        "execution_policy": "Actions are dependency-gated. The host agent executes them with its approved tools; the framework tracks state and evidence.",
        "failure_policy": "A failed action returns to the host agent for repair and retest. Retry limits and NOT VERIFIED states prevent false completion.",
    }
