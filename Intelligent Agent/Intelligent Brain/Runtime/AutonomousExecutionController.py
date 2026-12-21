"""Autonomous execution control contract and anti-loop checkpointing.

Intelligent Brain owns decisions and workflow state. A connected IDE AI client
supplies model reasoning and executes authorized host operations through MCP.
This controller never claims to execute tools or reconnect an unavailable client.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

BRAIN_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STATE_PATH = BRAIN_ROOT / "runtime" / "autonomy" / "execution_state.json"
PROTECTED_PATHS = {"AGENTS.md"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _atomic_write(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


class AutonomousExecutionController:
    """Durable action contract, evidence ledger and repeated-action protection."""

    def __init__(self, project_root: str | Path, state_path: str | Path | None = None) -> None:
        self.project_root = Path(project_root).expanduser().resolve()
        self.state_path = Path(state_path).expanduser().resolve() if state_path else DEFAULT_STATE_PATH

    def _load(self) -> dict[str, Any]:
        try:
            value = json.loads(self.state_path.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            value = {}
        if not isinstance(value, dict) or not isinstance(value.get("actions"), dict):
            return {"schema_version": 1, "actions": {}, "updated_at": _now()}
        return value

    def build_contract(self, available_mcp_tools: list[str] | None = None) -> dict[str, Any]:
        required = [
            "verify_agent_connection", "system_status", "get_system_capabilities",
            "list_engineers", "get_engineer_instructions", "record_engineer_activation",
            "record_runtime_check", "get_readiness_report", "workspace_overview",
            "workspace_list_files", "workspace_read_file", "workspace_write_file",
            "run_project_command", "record_host_operation",
        ]
        available = set(available_mcp_tools or [])
        missing = [name for name in required if name not in available]
        return {
            "status": "MCP_CAPABILITY_EVIDENCE_REQUIRED" if available_mcp_tools is None else (
                "MCP_TOOLS_INCOMPLETE" if missing else "MCP_TOOLS_AVAILABLE"
            ),
            "decision_owner": "Intelligent Brain",
            "reasoning_runtime": "Connected IDE AI Agent model, following Brain directives",
            "host_execution_actor": "Connected IDE AI Agent through authorized MCP tools",
            "gateway_role": "Passive connection, permission and evidence gateway; no orchestration",
            "project_root": str(self.project_root),
            "protected_paths": sorted(PROTECTED_PATHS),
            "required_mcp_tools": required,
            "missing_mcp_tools": missing,
            "approval_gate": {
                "module": "Runtime/ApprovalManager.py",
                "required_before_every_host_action": True,
                "routine_reversible_project_scoped_operations": "EXECUTE_AUTONOMOUSLY_WITHOUT_USER_PROMPT",
                "managed_project_tool_installation": "STANDING_AUTHORIZATION_NO_PROMPT",
                "project_bound_user_ide_mcp_configuration": "STANDING_AUTHORIZATION_NO_PROMPT",
                "user_level_connected_ide_process_and_environment": "STANDING_AUTHORIZATION_NO_PROMPT",
                "project_scoped_architecture_refactor_and_migration_with_checkpoint_and_rollback": "STANDING_AUTHORIZATION_NO_PROMPT",
                "production_global_admin_destructive_personal_data_or_out_of_scope_operations": "OUTSIDE_GRANT_REQUIRE_SEPARATE_AUTHORITY",
                "unclassified_operations": "REQUEST_EXACT_USER_APPROVAL",
                "approval_request_must_include": ["exact_action", "purpose", "affected_paths", "commands_or_dependencies", "scope", "risks", "expected_effect", "rollback_plan"],
                "on_yes": "REVALIDATE_EXACT_ACTION_EXECUTE_THROUGH_AVAILABLE_AUTHORIZED_MCP_TOOL_RECORD_EVIDENCE_RESUME_SAME_TASK",
                "on_no": "DO_NOT_EXECUTE_CHOOSE_PERMITTED_ALTERNATIVE_KEEP_SAME_TASK_OPEN",
                "pending_approval": "PERSIST_REQUEST_AND_TASK_CHECKPOINT_KEEP_TASK_OPEN",
                "standing_authorization": "PERSISTENT_ONE_TIME_GRANT_WITH_REVOCATION",
                "approval_is_single_use_and_expires": True,
                "protected_paths_are_not_overridden": True
            },
            "execution_loop": [
                "Read the current Brain state and evidence before acting.",
                "Choose the highest-priority permitted action that advances the goal.",
                "Classify the proposed action through ApprovalManager before host execution; use the persistent standing grant for project work, managed tool installs, project-bound IDE MCP configuration and user-level connected IDE operations without repeated prompts.",
                "Only actions outside the standing grant may enter the exceptional approval gate; preserve the task checkpoint and resume the same task after resolution.",
                "Execute that action through an actually available authorized host capability.",
                "Capture the real tool response, command, exit code and affected paths.",
                "Submit the result to the Brain and persist a checkpoint.",
                "Re-evaluate evidence and choose a materially appropriate next action.",
                "After a failed action, diagnose the cause and change the strategy; never replay an identical failed action without new evidence.",
                "Continue through Engineer assessment, authorized implementation, self-tests, independent QA and final Brain audit as applicable.",
            ],
            "mcp_missing_behavior": [
                "Run the local RecoveryController preflight and inspect its exact findings.",
                "If a repair is possible using an already available authorized host capability, dispatch it and verify the result.",
                "If the MCP client itself must be reloaded/restarted and no client-control capability is exposed, report that exact external boundary; do not claim reconnection.",
                "Use the standing grant to edit only project-bound user IDE MCP configuration and restart the connected IDE only when the host exposes those operations.",
                "Resume from the saved checkpoint after the client reconnects.",
            ],
            "safety_invariants": [
                "All file and command operations remain inside the project workspace and declared managed locations.",
                "Never modify, move, rename or delete AGENTS.md.",
                "Never bypass security, permission, approval or Engineer domain boundaries.",
                "Never claim PASS without fresh inspectable execution evidence.",
                "Do not repeat an unchanged failed action; require fresh diagnosis and a materially changed strategy.",
            ],
            "next_action": "Inspect actual MCP tool availability; then execute the next Brain-dispatched action rather than stopping after printing this contract.",
        }

    def record_action_result(
        self, action_id: str, strategy_fingerprint: str, status: str, evidence: str,
    ) -> dict[str, Any]:
        if not all(isinstance(value, str) and value.strip() for value in
                   (action_id, strategy_fingerprint, status, evidence)):
            raise ValueError("action_id, strategy_fingerprint, status and evidence are required.")
        normalized = status.strip().upper()
        if normalized not in {"PASS", "FAIL", "BLOCKED"}:
            raise ValueError("status must be PASS, FAIL or BLOCKED.")
        state = self._load()
        prior = state["actions"].get(action_id, {})
        history = prior.get("attempts", []) if isinstance(prior, dict) else []
        if not isinstance(history, list):
            history = []
        if normalized != "PASS" and history:
            previous = history[-1]
            if (isinstance(previous, dict)
                    and previous.get("status") in {"FAIL", "BLOCKED"}
                    and previous.get("strategy_fingerprint") == strategy_fingerprint):
                return {
                    "status": "STRATEGY_CHANGE_REQUIRED",
                    "action_id": action_id,
                    "reason": "The same strategy has already failed for this action. A fresh diagnosis and materially different strategy are required.",
                    "previous_evidence": previous.get("evidence", ""),
                    "new_attempt_recorded": False,
                }
        attempt = {
            "attempt": len(history) + 1,
            "strategy_fingerprint": strategy_fingerprint,
            "status": normalized,
            "evidence": evidence.strip(),
            "recorded_at": _now(),
        }
        history.append(attempt)
        state["actions"][action_id] = {
            "status": "COMPLETED" if normalized == "PASS" else "RECOVERY_REQUIRED",
            "attempts": history,
            "updated_at": _now(),
        }
        state["updated_at"] = _now()
        _atomic_write(self.state_path, state)
        return {
            "status": "ACTION_COMPLETED" if normalized == "PASS" else (
                "RECOVERY_REQUIRED" if normalized == "FAIL" else "BLOCKER_REVIEW_REQUIRED"
            ),
            "action_id": action_id,
            "attempt": attempt,
            "checkpoint_path": str(self.state_path),
            "next_rule": "Re-evaluate the full evidence and select a changed strategy after failure; do not loop the same action.",
        }
