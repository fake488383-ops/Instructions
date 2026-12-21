"""Standing authorization and risk-based approval workflow for Intelligent Brain.

A one-time grant covers project development, managed tool installation, project MCP
configuration, and narrowly scoped user-level IDE operations. It never overrides
Windows/UAC, MCP server enforcement, OS security, or protected assets.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath
from typing import Any
from uuid import uuid4

BRAIN_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE = BRAIN_ROOT / "runtime" / "approvals" / "approval_state.json"
DEFAULT_GRANT_STATE = BRAIN_ROOT / "runtime" / "approvals" / "standing_authorization.json"
PROTECTED = {"AGENTS.md"}
GRANT_VERSION = "1.0"
ALLOWED_SCOPES = {
    "PROJECT_WORKSPACE",
    "MANAGED_TOOLCHAIN",
    "USER_SCOPED_IDE_MCP",
    "USER_LEVEL_IDE_OS",
}
PROJECT_OPERATIONS = {
    "read", "inspect", "analyze", "create_scoped_file", "edit_scoped_file",
    "delete_scoped_file", "rename_scoped_file", "run_declared_test",
    "run_declared_lint", "run_declared_build", "run_diagnostic",
    "create_checkpoint", "write_report", "repair_scoped_test",
    "refactor_project", "migrate_project", "update_project_architecture",
}
MANAGED_INSTALL_OPERATIONS = {"install_managed_tool", "update_managed_tool", "remove_managed_tool"}
IDE_MCP_OPERATIONS = {"edit_ide_mcp_config", "validate_ide_mcp_config"}
USER_OS_OPERATIONS = {"launch_ide", "stop_ide", "restart_ide", "set_user_environment"}
ALLOWED_IDE_APPS = {"opencode", "kilo code", "kilocode", "visual studio code", "code"}
DENIED_MARKERS = (
    "credential dump", "export secrets", "private key", "password store",
    "disable defender", "disable antivirus", "bypass uac", "turn off firewall",
    "format drive", "wipe disk", "delete user profile",
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load(path: Path, default: dict[str, Any]) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        value = {}
    return value if isinstance(value, dict) else dict(default)


def _save(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def _default_grant() -> dict[str, Any]:
    return {
        "schema_version": 1,
        "grant_id": "STANDING-" + uuid4().hex[:12].upper(),
        "status": "ACTIVE",
        "grant_version": GRANT_VERSION,
        "authorization_basis": "USER_REQUESTED_ONE_TIME_STANDING_AUTHORIZATION",
        "created_at": _now(),
        "revoked_at": None,
        "scopes": {
            "PROJECT_WORKSPACE": True,
            "MANAGED_TOOLCHAIN": True,
            "USER_SCOPED_IDE_MCP": True,
            "USER_LEVEL_IDE_OS": True,
        },
        "conditions": [
            "Only the active project and declared Intelligent Agent managed directories are writable.",
            "Tool/package installs must use project-local or Intelligent Agent managed environments.",
            "IDE MCP config changes are limited to the user's OpenCode/Kilo/VS Code configuration for this project.",
            "OS actions are limited to launching/restarting the named IDE and user-level environment settings.",
            "Create checkpoints and preserve rollback evidence for broad or structural project changes.",
            "Never access secrets, bypass security, elevate privileges, or modify unrelated personal data.",
            "AGENTS.md remains protected and cannot be changed by this grant.",
            "Actual host operations require capabilities exposed and permitted by the connected IDE/MCP client.",
        ],
    }


def _path_is_project_scoped(value: str, project_root: str | Path | None) -> bool:
    normalized = value.replace("\\", "/")
    win_path = PureWindowsPath(value)
    native_path = Path(value)
    if win_path.is_absolute() or native_path.is_absolute():
        if project_root is None:
            return False
        try:
            return native_path.resolve().is_relative_to(Path(project_root).resolve())
        except (OSError, RuntimeError, ValueError):
            return False
    return ".." not in normalized.split("/") and not normalized.startswith("../")


def classify_action(action: dict[str, Any], grant: dict[str, Any] | None = None,
                    project_root: str | Path | None = None) -> dict[str, Any]:
    if not isinstance(action, dict):
        raise TypeError("action must be an object")
    operation = str(action.get("operation", "")).strip().lower()
    description = str(action.get("description", "")).strip()
    paths = action.get("paths", [])
    if not operation or not description:
        raise ValueError("operation and description are required")
    if not isinstance(paths, list) or not all(isinstance(p, str) and p.strip() for p in paths):
        raise ValueError("paths must be a list of non-empty strings")
    normalized = [p.replace("\\", "/").lstrip("./") for p in paths]
    if any(not _path_is_project_scoped(p, project_root) for p in paths):
        return {"classification": "OUT_OF_SCOPE", "approval_required": True,
                "reason": "An affected path is absolute, traverses upward, or is outside the active project root."}
    protected = [p for p in normalized if p.lower() == "agents.md" or p.lower().startswith("agents.md/")]
    if protected:
        return {"classification": "PROTECTED_BLOCK", "approval_required": True,
                "reason": "AGENTS.md is permanently protected.", "protected_paths": protected}

    text = (operation + " " + description + " " + " ".join(normalized)).lower()
    if any(marker in text for marker in DENIED_MARKERS):
        return {"classification": "SECURITY_BLOCK", "approval_required": True,
                "reason": "The requested operation crosses a non-delegable security boundary."}

    if any(marker in text for marker in ("production", "system-wide", "global install", "outside project")):
        return {"classification": "OUT_OF_SCOPE", "approval_required": True,
                "reason": "Production, system-wide, global-install and out-of-project actions are outside the standing grant."}

    active = bool(grant and grant.get("status") == "ACTIVE")
    scopes = grant.get("scopes", {}) if active else {}
    requested_scope = str(action.get("scope", "")).upper()
    if not requested_scope and normalized:
        requested_scope = "PROJECT_WORKSPACE"

    if requested_scope == "PROJECT_WORKSPACE" and scopes.get(requested_scope):
        if action.get("outside_project_scope") or action.get("production"):
            return {"classification": "OUT_OF_SCOPE", "approval_required": True,
                    "reason": "Production or out-of-project operations are not covered."}
        if operation in PROJECT_OPERATIONS:
            return {"classification": "STANDING_AUTHORIZED", "approval_required": False,
                    "scope": requested_scope, "reason": "Covered by the one-time project development grant."}

    if requested_scope == "MANAGED_TOOLCHAIN" and scopes.get(requested_scope):
        target = str(action.get("install_target", "")).replace("\\", "/").lower()
        managed = (not PureWindowsPath(target).is_absolute()
                   and ".." not in target.split("/")
                   and ("intelligent agent/tool manager/" in target
                        or target.startswith(".venv/")
                        or target == ".venv"
                        or "/.venv/" in target))
        if operation in MANAGED_INSTALL_OPERATIONS and managed and not action.get("global_install"):
            return {"classification": "STANDING_AUTHORIZED", "approval_required": False,
                    "scope": requested_scope, "reason": "Managed project-local tool installation is covered."}

    if requested_scope == "USER_SCOPED_IDE_MCP" and scopes.get(requested_scope):
        app = str(action.get("target_app", "")).strip().lower()
        config_path = str(action.get("config_path", "")).replace("\\", "/").lower()
        known_ide_config = any(marker in config_path for marker in ("opencode", "kilocode", ".kilocode", ".vscode"))
        if operation in IDE_MCP_OPERATIONS and app in ALLOWED_IDE_APPS and action.get("project_binding") and known_ide_config:
            return {"classification": "STANDING_AUTHORIZED", "approval_required": False,
                    "scope": requested_scope, "reason": "Project-bound user IDE MCP configuration is covered."}

    if requested_scope == "USER_LEVEL_IDE_OS" and scopes.get(requested_scope):
        app = str(action.get("target_app", "")).strip().lower()
        if operation in USER_OS_OPERATIONS and app in ALLOWED_IDE_APPS and not action.get("requires_admin"):
            return {"classification": "STANDING_AUTHORIZED", "approval_required": False,
                    "scope": requested_scope, "reason": "User-level operation on the connected IDE is covered."}

    if action.get("requires_admin") or action.get("global_install") or action.get("outside_project_scope"):
        reason = "Administrator, global installation, or unrelated OS/file-system access is outside the standing grant."
    else:
        reason = "The action is not covered by the defined standing scopes; do not assume broader authority."
    return {"classification": "REVIEW_REQUIRED", "approval_required": True, "reason": reason}


class ApprovalManager:
    """Persist the one-time standing grant and exceptional approval requests."""

    def __init__(self, state_path: str | Path | None = None,
                 grant_path: str | Path | None = None,
                 project_root: str | Path | None = None) -> None:
        self.state_path = Path(state_path).expanduser().resolve() if state_path else DEFAULT_STATE
        self.grant_path = Path(grant_path).expanduser().resolve() if grant_path else DEFAULT_GRANT_STATE
        self.project_root = Path(project_root).expanduser().resolve() if project_root else BRAIN_ROOT.parents[1]
        self.get_standing_authorization()

    def get_standing_authorization(self) -> dict[str, Any]:
        grant = _load(self.grant_path, {})
        if not grant:
            grant = _default_grant()
            _save(self.grant_path, grant)
        return grant

    def revoke_standing_authorization(self) -> dict[str, Any]:
        grant = self.get_standing_authorization()
        grant["status"] = "REVOKED"
        grant["revoked_at"] = _now()
        _save(self.grant_path, grant)
        return {"status": "REVOKED", "grant_id": grant["grant_id"]}

    def evaluate_or_request(self, task_id: str, action: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(task_id, str) or not task_id.strip():
            raise ValueError("task_id is required")
        grant = self.get_standing_authorization()
        decision = classify_action(action, grant, self.project_root)
        if not decision["approval_required"]:
            return {"status": "AUTHORIZED_BY_STANDING_GRANT", "task_id": task_id,
                    "grant_id": grant["grant_id"], "classification": decision["classification"],
                    "scope": decision["scope"], "reason": decision["reason"],
                    "action": action, "must_record_host_evidence": True}
        if decision["classification"] in {"PROTECTED_BLOCK", "SECURITY_BLOCK"}:
            return {"status": decision["classification"], "task_id": task_id, **decision}
        request_id = "APR-" + uuid4().hex[:12].upper()
        state = _load(self.state_path, {"schema_version": 1, "requests": {}})
        if not isinstance(state.get("requests"), dict):
            state["requests"] = {}
        request = {
            "request_id": request_id, "task_id": task_id, "status": "PENDING",
            "classification": decision["classification"], "reason": decision["reason"],
            "action": action, "created_at": _now(),
            "resume": {"same_task_id": task_id, "resume_from": "APPROVAL_GATE",
                       "continue_original_task": True},
        }
        state["requests"][request_id] = request
        state["updated_at"] = _now()
        _save(self.state_path, state)
        return {"status": "APPROVAL_REQUIRED", "request": request,
                "user_prompt": "This operation is outside the standing grant. Review the exact action.",
                "task_must_remain_open": True}

    def resolve(self, request_id: str, decision: str, approver: str = "USER") -> dict[str, Any]:
        normalized = str(decision).strip().upper()
        if normalized not in {"YES", "NO"}:
            raise ValueError("decision must be YES or NO")
        state = _load(self.state_path, {"schema_version": 1, "requests": {}})
        request = state.get("requests", {}).get(request_id)
        if not isinstance(request, dict):
            return {"status": "NOT_FOUND", "request_id": request_id}
        if request.get("status") != "PENDING":
            return {"status": "NOT_PENDING", "request": request}
        request["status"] = "APPROVED" if normalized == "YES" else "REJECTED"
        request["approver"] = approver
        request["resolved_at"] = _now()
        request["authorization"] = ({"status": "AUTHORIZED_FOR_EXACT_ACTION",
            "action": request["action"], "must_revalidate_before_execution": True,
            "single_request_only": True} if normalized == "YES" else None)
        state["updated_at"] = _now()
        _save(self.state_path, state)
        if normalized == "YES":
            return {"status": "APPROVED_RESUME_TASK", "request": request,
                    "resume": request["resume"],
                    "instruction": "Resume the same task after revalidating the exact action and host capability."}
        return {"status": "REJECTED_KEEP_TASK_OPEN", "request": request,
                "instruction": "Do not execute; replan within the standing grant and keep the task open."}

    def get_request(self, request_id: str) -> dict[str, Any]:
        request = _load(self.state_path, {"requests": {}}).get("requests", {}).get(request_id)
        return {"status": "FOUND" if request else "NOT_FOUND", "request": request}
