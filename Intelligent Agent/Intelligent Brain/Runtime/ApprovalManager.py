"""Risk-based autonomy and resumable user approval workflow for Intelligent Brain.

The Brain decides whether an action is routine, high-impact, or externally dependent.
This module records approval decisions; the connected IDE agent executes only the
approved, revalidated action through capabilities actually exposed by its host.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

BRAIN_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE = BRAIN_ROOT / "runtime" / "approvals" / "approval_state.json"
PROTECTED = {"AGENTS.md"}
EXTERNAL_MARKERS = (
    "install", "uninstall", "package", "dependency", "extension", "plugin",
    "mcp server", "tool server", "external tool", "download", "network",
    "credential", "token", "global environment", "system-wide",
)
HIGH_IMPACT_MARKERS = (
    "architecture migration", "breaking change", "public api", "database migration",
    "security policy", "permission policy", "governance policy", "production deployment",
    "bulk delete", "mass rename", "large refactor", "data destruction",
)
LOW_RISK_OPERATIONS = {
    "read", "inspect", "analyze", "create_scoped_file", "edit_scoped_file",
    "run_declared_test", "run_declared_lint", "run_declared_build",
    "create_checkpoint", "write_report", "repair_scoped_test",
}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _iso() -> str:
    return _now().isoformat()


def _load(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        value = {}
    if not isinstance(value, dict) or not isinstance(value.get("requests"), dict):
        return {"schema_version": 1, "requests": {}}
    return value


def _save(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def classify_action(action: dict[str, Any]) -> dict[str, Any]:
    """Classify an action from explicit operation, scope, impact and dependency evidence."""
    if not isinstance(action, dict):
        raise TypeError("action must be an object")
    operation = str(action.get("operation", "")).strip().lower()
    description = str(action.get("description", "")).strip()
    paths = action.get("paths", [])
    if not operation or not description:
        raise ValueError("operation and description are required")
    if not isinstance(paths, list) or not all(isinstance(p, str) and p.strip() for p in paths):
        raise ValueError("paths must be a list of non-empty strings")
    normalized_paths = [p.replace("\\", "/").lstrip("./") for p in paths]
    protected = [p for p in normalized_paths if p == "AGENTS.md" or p.startswith("AGENTS.md/")]
    if protected:
        return {
            "classification": "PROTECTED_BLOCK",
            "approval_required": True,
            "reason": "AGENTS.md is protected and cannot be changed without a separate, explicit, specific user instruction.",
            "protected_paths": protected,
        }
    text = (operation + " " + description + " " + " ".join(normalized_paths)).lower()
    external = bool(action.get("external_dependency")) or any(marker in text for marker in EXTERNAL_MARKERS)
    high = bool(action.get("high_impact")) or any(marker in text for marker in HIGH_IMPACT_MARKERS)
    destructive = bool(action.get("destructive")) or operation in {"delete", "bulk_delete", "overwrite_many"}
    outside_scope = bool(action.get("outside_project_scope"))
    broad = bool(action.get("broad_scope")) or len(normalized_paths) >= 8
    if external:
        return {"classification": "EXTERNAL_DEPENDENCY", "approval_required": True,
                "reason": "External tools, packages, plugins, MCP servers, downloads or network-dependent changes require user approval."}
    if high or destructive or outside_scope or broad:
        return {"classification": "HIGH_IMPACT", "approval_required": True,
                "reason": "High-impact, destructive, broad-scope or out-of-project changes require user approval."}
    if operation in LOW_RISK_OPERATIONS and not action.get("destructive"):
        return {"classification": "ROUTINE_AUTONOMOUS", "approval_required": False,
                "reason": "Routine, reversible, project-scoped operation covered by standing grants."}
    return {"classification": "REVIEW_REQUIRED", "approval_required": True,
            "reason": "The action is not explicitly covered by the routine-operation allowlist; request approval rather than assume authority."}


class ApprovalManager:
    """Persist approval requests and return a resumable authorization receipt."""

    def __init__(self, state_path: str | Path | None = None, ttl_hours: int = 24) -> None:
        self.state_path = Path(state_path).expanduser().resolve() if state_path else DEFAULT_STATE
        self.ttl_hours = max(1, int(ttl_hours))

    def evaluate_or_request(self, task_id: str, action: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(task_id, str) or not task_id.strip():
            raise ValueError("task_id is required")
        decision = classify_action(action)
        if not decision["approval_required"]:
            return {"status": "AUTHORIZED_AUTONOMOUSLY", "task_id": task_id,
                    "classification": decision["classification"], "reason": decision["reason"],
                    "action": action}
        if decision["classification"] == "PROTECTED_BLOCK":
            return {"status": "PROTECTED_BLOCK", "task_id": task_id, **decision}
        request_id = "APR-" + uuid4().hex[:12].upper()
        request = {
            "request_id": request_id,
            "task_id": task_id,
            "status": "PENDING",
            "classification": decision["classification"],
            "reason": decision["reason"],
            "action": action,
            "created_at": _iso(),
            "expires_at": (_now() + timedelta(hours=self.ttl_hours)).isoformat(),
            "resume": {"same_task_id": task_id, "resume_from": "APPROVAL_GATE",
                       "continue_original_task": True},
        }
        state = _load(self.state_path)
        state["requests"][request_id] = request
        state["updated_at"] = _iso()
        _save(self.state_path, state)
        return {"status": "APPROVAL_REQUIRED", "request": request,
                "user_prompt": "Approval required: review the exact action and approve or reject it.",
                "task_must_remain_open": True}

    def resolve(self, request_id: str, decision: str, approver: str = "USER") -> dict[str, Any]:
        normalized = str(decision).strip().upper()
        if normalized not in {"YES", "NO"}:
            raise ValueError("decision must be YES or NO")
        state = _load(self.state_path)
        request = state["requests"].get(request_id)
        if not isinstance(request, dict):
            return {"status": "NOT_FOUND", "request_id": request_id}
        if request.get("status") != "PENDING":
            return {"status": "NOT_PENDING", "request": request}
        try:
            expired = _now() > datetime.fromisoformat(request["expires_at"])
        except (KeyError, ValueError, TypeError):
            expired = True
        if expired:
            request["status"] = "EXPIRED"
            request["resolved_at"] = _iso()
            state["updated_at"] = _iso()
            _save(self.state_path, state)
            return {"status": "EXPIRED", "request": request}
        request["status"] = "APPROVED" if normalized == "YES" else "REJECTED"
        request["approver"] = approver
        request["resolved_at"] = _iso()
        request["authorization"] = ({
            "status": "AUTHORIZED_FOR_EXACT_ACTION",
            "action": request["action"],
            "must_revalidate_before_execution": True,
            "single_request_only": True,
        } if normalized == "YES" else None)
        state["updated_at"] = _iso()
        _save(self.state_path, state)
        if normalized == "YES":
            return {"status": "APPROVED_RESUME_TASK", "request": request,
                    "resume": request["resume"],
                    "instruction": "Resume the same task; revalidate the exact approved action and execute only through currently available authorized host tools."}
        return {"status": "REJECTED_KEEP_TASK_OPEN", "request": request,
                "instruction": "Do not execute the rejected action. Replan using an allowed alternative and continue the same task."}

    def get_request(self, request_id: str) -> dict[str, Any]:
        request = _load(self.state_path)["requests"].get(request_id)
        return {"status": "FOUND" if request else "NOT_FOUND", "request": request}
