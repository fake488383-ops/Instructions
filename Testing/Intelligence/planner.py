"""Transparent, explainable risk-based verification planning."""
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
        checks += ["clean_build", "configuration_validation"]
    if task.get("meaningful_change", True):
        checks += ["qa_independent_review", "regression_impact"]
    return {
        "task_id": task["task_id"],
        "risk_level": task.get("risk_level", "UNASSESSED"),
        "checks": list(dict.fromkeys(checks)),
        "rationale": "Checks are selected from declared change signals; refine after inspecting actual project impact.",
        "limitations": ["This planner proposes checks; it does not execute them or prove coverage."]
    }
