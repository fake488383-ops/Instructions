"""Risk-based, discovery-aware verification planning (planning only; no execution)."""
from __future__ import annotations

DISCOVERY_DIMENSIONS = {
    "interactive_ui": "manual_user_journey",
    "native_ui_bridge": "native_bridge_contract",
    "api_surface": "api_contract",
    "native_or_build": "build_and_runtime",
    "python": "python_behavior",
    "project_configuration": "configuration_compatibility",
    "frontend": "frontend_behavior",
}


def build_plan(task: dict) -> dict:
    if not isinstance(task, dict) or not task.get("task_id"):
        raise ValueError("task.task_id is required")

    checks = ["requirements_traceability", "changed_component_smoke"]
    discovery = task.get("discovery_evidence", {})
    if not isinstance(discovery, dict):
        discovery = {}
    discovered_surfaces = discovery.get("detected_surfaces", [])
    if not isinstance(discovered_surfaces, list):
        discovered_surfaces = []
    dimensions = [
        DISCOVERY_DIMENSIONS[surface]
        for surface in discovered_surfaces
        if isinstance(surface, str) and surface in DISCOVERY_DIMENSIONS
    ]

    # Explicit risk signals supplement project discovery; they never replace it.
    risks = task.get("risk_areas", [])
    if isinstance(risks, list):
        dimensions.extend(
            str(item).strip().lower().replace(" ", "_")
            for item in risks if isinstance(item, str) and item.strip()
        )
    explicit_dimensions = task.get("required_verification_dimensions", [])
    if isinstance(explicit_dimensions, list):
        dimensions.extend(
            str(item).strip()
            for item in explicit_dimensions if isinstance(item, str) and item.strip()
        )

    dimensions = list(dict.fromkeys(dimensions))
    checks.extend(dimensions)

    changed = set(task.get("changed_components", []))
    dependency_map = task.get("dependency_map", {})
    test_map = task.get("component_test_map", {})
    impacted = set(task.get("explicit_impacted_components", []))
    if isinstance(dependency_map, dict):
        for component in changed:
            impacted.add(component)
            dependants = dependency_map.get(component, [])
            if isinstance(dependants, (list, tuple, set)):
                impacted.update(dependants)

    selected_tests = set(task.get("explicit_impacted_tests", []))
    if isinstance(test_map, dict):
        for component in impacted:
            tests = test_map.get(component, [])
            if isinstance(tests, (list, tuple, set)):
                selected_tests.update(tests)

    discovered_tests = discovery.get("discovered_test_files", [])
    if not isinstance(discovered_tests, list):
        discovered_tests = []
    candidate_existing_tests = sorted({
        str(path) for path in discovered_tests
        if isinstance(path, str) and path.strip()
    })

    impact_complete = task.get("impact_analysis_complete") is True
    discovery_complete = (
        discovery.get("status") == "DISCOVERED"
        and discovery.get("scope_mode") == "CHANGED_FILES"
        and bool(discovery.get("changed_files"))
    )
    scope_known = impact_complete and discovery_complete and not task.get("scope_unknown")
    if not scope_known:
        regression_scope = "FULL_SUITE_REQUIRED"
        checks.append("full_regression_suite")
        rationale = (
            "Changed scope or dependency impact is unknown/incomplete; broaden regression. "
            "A full inventory alone does not prove change impact."
        )
    else:
        regression_scope = "IMPACTED_ONLY"
        checks.append("impacted_regression_suite")
        rationale = "Run focused tests for discovered changed components and their verified dependants."

    parallel_groups = []
    for item in task.get("independent_work_items", []):
        if isinstance(item, dict) and item.get("independent") is True and item.get("work_item_id"):
            parallel_groups.append(item["work_item_id"])

    return {
        "task_id": task["task_id"],
        "risk_level": task.get("risk_level", "UNASSESSED"),
        "checks": list(dict.fromkeys(checks)),
        "verification_dimensions": dimensions,
        "discovered_surfaces": sorted({
            str(surface) for surface in discovered_surfaces if isinstance(surface, str)
        }),
        "candidate_existing_tests": candidate_existing_tests,
        "selected_tests": sorted(str(test) for test in selected_tests),
        "regression_scope": regression_scope,
        "impacted_components": sorted(str(item) for item in impacted),
        "parallel_eligible_work_items": parallel_groups,
        "reuse_context": task.get("verified_context_refs", []),
        "discovery_status": discovery.get("status", "NOT PROVIDED"),
        "rationale": rationale,
        "execution_status": "NOT EXECUTED",
        "limitations": [
            "This planner proposes scope only; it does not dispatch Engineers or execute tests.",
            "Discovered test files are candidates, not proof that they are relevant or passed.",
            "Concrete scenarios must be derived by QA from the actual implementation and acceptance criteria.",
            "A missing or stale dependency map or incomplete changed-file discovery requires broader regression.",
        ],
    }
