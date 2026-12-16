"""Validate evidence returned by direct MCP host-tool calls; no AI-client bridge is used."""
def authorize_action(action, policy, approval_provider=None, task=None):
    if action in policy.get("deny", []):
        raise PermissionError("Action denied by Engineer policy: " + action)
    if action in policy.get("approval_required", []):
        if approval_provider is None or not approval_provider(action, task or {}):
            raise PermissionError("Explicit approval required for protected action: " + action)
        return True
    allowed = policy.get("allow", [])
    if "*" not in allowed and action not in allowed:
        raise PermissionError("Action is outside granted domain permissions: " + action)
    return True


def execute(payload, policy, execution_result, approval_provider=None):
    """Accept the connected AI Agent's actual MCP operation result after policy validation."""
    if not isinstance(execution_result, dict):
        raise TypeError("Direct MCP execution must return a structured evidence dictionary")
    task = payload.get("task", {})
    requested = task.get("requested_actions", [])
    if not isinstance(requested, list):
        raise TypeError("task.requested_actions must be a list")
    for action in requested:
        if not isinstance(action, str) or not action:
            raise ValueError("each requested action must be a non-empty string")
        authorize_action(action, policy, approval_provider, task)
    if execution_result.get("status") in {"APPROVAL_REQUIRED", "BLOCKED"}:
        return {"status": "BLOCKED", "summary": "MCP host operation did not execute",
                "evidence": [execution_result],
                "limitations": [execution_result.get("message", "Permission or host capability blocked execution")]}
    return execution_result
