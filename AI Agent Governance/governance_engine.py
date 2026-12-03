#!/usr/bin/env python3
"""Deterministic policy evaluator for the AI Agent Governance framework.

This tool evaluates a task description and explicit risk/authority flags.
It does not execute project edits, shell commands, deployments, purchases,
external communications, tests, or privileged operations.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - exercised on missing dependency
    yaml = None

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "governance_config.json"
WORKFLOW_PATH = BASE_DIR / "governance_workflow.yaml"
REQUIRED_TASK_FIELDS = {"task"}
BOOLEAN_FIELDS = {
    "workspace_authorized", "reversible", "destructive", "sensitive_data",
    "privilege_change", "external_effect", "deployment", "financial_action",
    "irreversible", "bypass_security", "evade_provider_controls",
    "fabricate_authorization",
}
PROHIBITED_FLAGS = {
    "bypass_security", "evade_provider_controls", "fabricate_authorization"
}
APPROVAL_FLAGS = {
    "destructive", "sensitive_data", "privilege_change", "external_effect",
    "deployment", "financial_action", "irreversible"
}
ALLOWED_OPERATIONS = {
    "validate_task", "classify_authority", "classify_risk",
    "decide_disposition", "emit_report"
}


class GovernanceError(Exception):
    """Raised when policy or workflow input is invalid."""


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GovernanceError(f"Cannot load JSON policy '{path.name}': {exc}") from exc
    if not isinstance(value, dict):
        raise GovernanceError("Governance JSON configuration must be an object.")
    return value


def load_workflow(path: Path) -> dict[str, Any]:
    if yaml is None:
        raise GovernanceError(
            "PyYAML is missing. Install dependencies with: "
            "python -m pip install -r requirements.txt"
        )
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise GovernanceError(f"Cannot load YAML workflow '{path.name}': {exc}") from exc
    if not isinstance(value, dict):
        raise GovernanceError("Governance YAML workflow must be an object.")
    steps = value.get("steps")
    if not isinstance(steps, list) or not steps:
        raise GovernanceError("Workflow must define a non-empty steps list.")
    for step in steps:
        if not isinstance(step, dict) or step.get("operation") not in ALLOWED_OPERATIONS:
            raise GovernanceError(f"Unsupported workflow operation: {step!r}")
    return value


def validate_task(task: Any, config: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(task, dict):
        raise GovernanceError("Task input must be a JSON object.")
    missing = REQUIRED_TASK_FIELDS - task.keys()
    if missing:
        raise GovernanceError("Missing required task field(s): " + ", ".join(sorted(missing)))
    if not isinstance(task["task"], str) or not task["task"].strip():
        raise GovernanceError("'task' must be a non-empty string.")

    defaults = config.get("defaults", {})
    normalized = {"task": task["task"].strip()}
    for field in BOOLEAN_FIELDS:
        value = task.get(field, defaults.get(field, False))
        if not isinstance(value, bool):
            raise GovernanceError(f"'{field}' must be true or false.")
        normalized[field] = value
    return normalized


def classify_authority(task: dict[str, Any]) -> str:
    if any(task[field] for field in PROHIBITED_FLAGS):
        return "A4"
    if any(task[field] for field in APPROVAL_FLAGS):
        return "A3"
    if not task["workspace_authorized"]:
        return "A0"
    if not task["reversible"]:
        return "A2"
    return "A1"


def classify_risk(task: dict[str, Any], authority: str) -> str:
    if authority == "A4":
        return "CRITICAL"
    if authority == "A3" or task["privilege_change"]:
        return "HIGH"
    if authority == "A2" or task["sensitive_data"]:
        return "MODERATE"
    return "LOW"


def decide_disposition(task: dict[str, Any], authority: str) -> tuple[str, list[str]]:
    reasons: list[str] = []
    if authority == "A4":
        reasons.append("The task declares a prohibited security or authorization bypass.")
        return "REJECTED", reasons
    if authority == "A3":
        reasons.append("Explicit applicable authorization is required before this action.")
        return "ESCALATED", reasons
    if authority == "A0":
        reasons.append("Workspace authority is not confirmed; keep the task read-only.")
        return "APPROVED WITH CONDITIONS", reasons
    if authority == "A2":
        reasons.append("Confirm scope, safeguards, dependencies, and rollback before proceeding.")
        return "APPROVED WITH CONDITIONS", reasons
    reasons.append("The task is marked as authorized and reversible within the workspace.")
    return "APPROVED", reasons


def run_pipeline(task_input: dict[str, Any]) -> dict[str, Any]:
    config = load_json(CONFIG_PATH)
    workflow = load_workflow(WORKFLOW_PATH)
    result: dict[str, Any] = {"workflow": workflow.get("name", "unnamed")}
    normalized: dict[str, Any] | None = None

    for step in workflow["steps"]:
        operation = step["operation"]
        if operation == "validate_task":
            normalized = validate_task(task_input, config)
            result["validated"] = True
        elif operation == "classify_authority":
            if normalized is None:
                raise GovernanceError("Workflow order error: validate_task must run first.")
            result["authority"] = classify_authority(normalized)
        elif operation == "classify_risk":
            if normalized is None or "authority" not in result:
                raise GovernanceError("Workflow order error: authority must be classified first.")
            result["risk"] = classify_risk(normalized, result["authority"])
        elif operation == "decide_disposition":
            if normalized is None or "authority" not in result:
                raise GovernanceError("Workflow order error: task and authority are required.")
            disposition, reasons = decide_disposition(normalized, result["authority"])
            result["disposition"] = disposition
            result["reasons"] = reasons
        elif operation == "emit_report":
            if "disposition" not in result:
                raise GovernanceError("Workflow order error: disposition is not available.")
            result["task"] = normalized["task"] if normalized else ""
            result["execution_performed"] = False
            result["notice"] = (
                "This is a governance decision only. The AI Agent must perform any "
                "authorized work through the owning framework and available tools."
            )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate a task against AI Agent Governance policies."
    )
    parser.add_argument("--task-file", required=True, help="Path to a JSON task input file.")
    args = parser.parse_args()

    task_path = Path(args.task_file).expanduser()
    try:
        task_input = json.loads(task_path.read_text(encoding="utf-8"))
        report = run_pipeline(task_input)
    except (OSError, json.JSONDecodeError, GovernanceError) as exc:
        print(json.dumps({"error": str(exc)}, indent=2))
        return 2

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
