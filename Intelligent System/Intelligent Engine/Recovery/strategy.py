"""Bounded, evidence-aware recovery helpers."""
from __future__ import annotations

import time


def classify_failure(error):
    transient = isinstance(error, (TimeoutError, ConnectionError))
    return {
        "category": type(error).__name__,
        "reason": str(error),
        "retry_recommended": transient,
        "requires_review": not transient,
        "safe_to_retry": transient,
    }


def retry_operation(operation, *, max_retries=1, retry_delay=0.0, on_retry=None):
    """Retry only transient failures; never retry validation or permission errors."""
    attempts = max(0, int(max_retries)) + 1
    for attempt in range(attempts):
        try:
            return operation()
        except Exception as error:
            failure = classify_failure(error)
            if not failure["safe_to_retry"] or attempt + 1 >= attempts:
                raise
            if callable(on_retry):
                on_retry({"attempt": attempt + 1, **failure})
            if retry_delay > 0:
                time.sleep(retry_delay)


def recover_failure(gateway, item, task, error):
    """Ask the connected agent to diagnose and safely repair a failed work item."""
    recover = getattr(gateway, "recover", None)
    if not callable(recover):
        return {"status": "NOT_AVAILABLE", "reason": "AgentGateway has no recover capability."}
    result = recover({
        "item": item,
        "task": task,
        "failure": classify_failure(error),
        "preserve_rollback": True,
        "scope": "authorized_project_workspace_only",
    })
    if not isinstance(result, dict):
        raise TypeError("AgentGateway recover must return a structured result.")
    if str(result.get("status", "")).upper() not in {"RECOVERED", "PASS"}:
        return {"status": "BLOCKED", "result": result}
    if not result.get("evidence"):
        raise ValueError("A recovered result requires repair evidence.")
    return {"status": "RECOVERED", "evidence": result["evidence"], "details": result}
