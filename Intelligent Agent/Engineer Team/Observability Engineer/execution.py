"""Enforce Engineer policy before delegating operations to the connected IDE agent."""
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


def execute(payload, policy, adapter, approval_provider=None):
    if adapter is None or not callable(getattr(adapter, "execute", None)):
        raise RuntimeError("IDE AI Agent adapter is not connected")
    task = payload.get("task", {})
    requested = task.get("requested_actions", [])
    if not isinstance(requested, list):
        raise TypeError("task.requested_actions must be a list")
    for action in requested:
        if not isinstance(action, str) or not action:
            raise ValueError("each requested action must be a non-empty string")
        authorize_action(action, policy, approval_provider, task)
    result = adapter.execute(payload)
    if not isinstance(result, dict):
        raise TypeError("IDE AI Agent must return a structured evidence dictionary")
    return result
