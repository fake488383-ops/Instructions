"""Risk-based, impact-aware verification planning (planning only; no execution)."""
def build_plan(task: dict) -> dict:
    if not isinstance(task, dict) or not task.get("task_id"):
        raise ValueError("task.task_id is required")
    signals = set(task.get("change_signals", []))
    checks = ["requirements_traceability", "changed_component_smoke"]
    if signals & {"api", "backend", "database", "integration"}:
        checks += ["api_contract", "integration", "data_integrity"]
    if signals & {"ui", "frontend", "user_journey"}:
        checks += ["ui_behavior", "end_to_end_user_journey"]
    if signals & {"auth", "security", "permissions"}:
        checks += ["security_regression", "authorization_negative_cases"]
    if signals & {"build", "dependency", "configuration"}:
        checks += ["incremental_build", "configuration_validation"]

    # Use an explicit dependency/test map when the host supplies one.
    changed = set(task.get("changed_components", []))
    dependency_map = task.get("dependency_map", {})
    test_map = task.get("component_test_map", {})
    impacted = set(task.get("explicit_impacted_components", []))
    for component in changed:
        impacted.add(component)
        impacted.update(dependency_map.get(component, []))
    selected_tests = set(task.get("explicit_impacted_tests", []))
    for component in impacted:
        selected_tests.update(test_map.get(component, []))

    scope_known = bool(task.get("impact_analysis_complete", False))
    if task.get("scope_unknown") or not scope_known:
        regression_scope = "FULL_SUITE_REQUIRED"
        checks.append("full_regression_suite")
        rationale = "Impact is unknown or incomplete; broaden regression rather than risk missing dependencies."
    else:
        regression_scope = "IMPACTED_ONLY"
        checks.append("impacted_regression_suite")
        rationale = "Run focused tests for changed components and their declared dependants."

    # Parallelism is only proposed for explicitly independent work items.
    parallel_groups = []
    for item in task.get("independent_work_items", []):
        if isinstance(item, dict) and item.get("independent") is True and item.get("work_item_id"):
            parallel_groups.append(item["work_item_id"])

    return {
        "task_id": task["task_id"],
        "risk_level": task.get("risk_level", "UNASSESSED"),
        "checks": list(dict.fromkeys(checks)),
        "regression_scope": regression_scope,
        "impacted_components": sorted(impacted),
        "selected_tests": sorted(selected_tests),
        "parallel_eligible_work_items": parallel_groups,
        "reuse_context": task.get("verified_context_refs", []),
        "rationale": rationale,
        "limitations": [
            "This planner proposes scope and parallel candidates; it does not execute tests or dispatch Engineers.",
            "A missing or stale dependency map must be treated as unknown impact and trigger broader regression."
        ]
    }
