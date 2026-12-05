"""Execute only explicitly configured, provider-advertised safe recovery actions."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


_ACTION_METHODS = {
    "refresh_session_status": "retrieve_session_status",
    "retrieve_session_output": "retrieve_session_output",
    "resume_existing_session": "resume_session",
}


class RecoveryExecutionError(RuntimeError):
    pass


class RecoveryExecutor:
    def __init__(self, config: dict[str, Any], *, max_attempts: int = 3,
                 data_root: str | None = None):
        from pathlib import Path
        self.config = config
        self.max_attempts = max(1, min(int(max_attempts), 5))
        configured_root = data_root or config.get("paths", {}).get("data_root", "Data")
        self.failure_memory_path = Path(configured_root).expanduser().resolve() / "failure-memory.jsonl"

    def execute(
        self, adapter: Any, strategy: dict[str, Any], session: dict[str, Any],
        run: dict[str, Any], *, task: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        recovery_config = self.config.get("recovery", {})
        action_id = strategy.get("action_id") or strategy.get("strategy_id")
        session_id = session.get("runtime_session_id")
        attempts = run.setdefault("recovery_attempts", [])
        record: dict[str, Any] = {
            "action_id": action_id, "runtime_session_id": session_id,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "status": "BLOCKED",
        }

        def finish(status: str, **extra: Any) -> dict[str, Any]:
            record.update(extra)
            record["status"] = status
            record["finished_at"] = datetime.now(timezone.utc).isoformat()
            attempts.append(record)
            run.setdefault("recovery", {})["last_attempt"] = record
            if status in {"FAILED", "NOT_VERIFIED"} and recovery_config.get("persist_failure_metadata", True):
                try:
                    from Intelligence.recovery import FailureMemory
                    FailureMemory(self.failure_memory_path).record_failure(
                        task or {"title": run.get("task_id", "active task")},
                        str(action_id or "unknown_action"),
                        str(extra.get("error") or extra.get("reason") or status),
                        approach=str(strategy.get("approach") or action_id or "unknown"),
                        error_category="recovery_execution",
                    )
                except Exception as memory_error:
                    record["failure_memory_error"] = f"{type(memory_error).__name__}: {memory_error}"
            return record

        if (not recovery_config.get("enabled")
                or not recovery_config.get("automatic_execution_enabled")
                or not recovery_config.get("execute_allowlisted_actions")
                or not recovery_config.get("auto_execute_only_safe_reversible_authorized_actions")):
            return finish("DISABLED", reason="Automatic recovery execution or its safety policy is disabled.")
        if len(attempts) >= self.max_attempts:
            return finish("ESCALATED", reason="Maximum recovery attempts reached.")
        if not isinstance(session_id, str) or not session_id.strip():
            return finish("BLOCKED", reason="No authentic runtime session ID.")
        allowed = recovery_config.get("allowed_actions", [])
        if action_id not in allowed or action_id not in _ACTION_METHODS:
            return finish("BLOCKED", reason="Action is not in the configured safe allowlist.")
        if not all(strategy.get(flag) is True for flag in ("safe", "reversible", "authorized")):
            return finish("APPROVAL_REQUIRED", reason="Safety, reversibility and authorization must all be explicitly true.")

        task_identity = task or {"title": run.get("task_id", "active task")}
        strategy_id = strategy.get("strategy_id") or str(action_id)
        from Intelligence.recovery import FailureMemory, task_fingerprint
        memory = FailureMemory(self.failure_memory_path)
        prior_failures = memory.records(task_fingerprint(task_identity))
        if recovery_config.get("never_repeat_failed_strategy", True) and any(
            item.get("strategy_id") == strategy_id for item in prior_failures
        ):
            return finish("SKIPPED_DUPLICATE", reason="This recovery strategy already failed for this task.")

        try:
            capabilities = adapter.report_supported_agent_dispatch()
            if not isinstance(capabilities, dict):
                raise RecoveryExecutionError("Provider capability response is invalid.")
            advertised = capabilities.get("recovery_actions", capabilities.get("supported_recovery_actions", []))
            if recovery_config.get("require_provider_capability_advertisement", True):
                if not isinstance(advertised, list) or action_id not in advertised:
                    return finish("UNSUPPORTED", reason="Provider has not advertised this recovery action.")
            method_name = _ACTION_METHODS[action_id]
            method = getattr(adapter, method_name, None)
            if not callable(method):
                return finish("UNSUPPORTED", reason=f"Provider adapter does not implement {method_name}.")
            if action_id == "resume_existing_session":
                if strategy.get("runtime_session_id", session_id) != session_id:
                    return finish("BLOCKED", reason="Recovery target does not match the existing session.")
                response = method(session_id, strategy.get("work_item", {}))
                if not isinstance(response, dict) or response.get("accepted") is not True:
                    return finish("FAILED", provider_response=response)
                verification = adapter.retrieve_session_status(session_id)
                if not isinstance(verification, dict):
                    return finish("NOT_VERIFIED", provider_response=response, reason="Post-resume status could not be retrieved.")
                state = str(verification.get("state", verification.get("status", "UNKNOWN"))).upper()
                verified = state in {"QUEUED", "RUNNING", "COMPLETED", "SUCCEEDED", "SUCCESS"}
                return finish("VERIFIED" if verified else "NOT_VERIFIED",
                              provider_response=response, verification=verification)
            if action_id == "refresh_session_status":
                response = method(session_id)
                verified = isinstance(response, dict) and bool(response)
                return finish("VERIFIED" if verified else "NOT_VERIFIED",
                              provider_response=response)
            response = method(session_id)
            verified = isinstance(response, (dict, str)) and bool(response)
            return finish("VERIFIED" if verified else "NOT_VERIFIED",
                          provider_response=response)
        except Exception as exc:
            return finish("FAILED", error=f"{type(exc).__name__}: {exc}")
