"""Permission gate for MCP host-operation evidence supplied by the connected IDE AI Agent."""

def authorize_action(action, policy, approval_provider=None, task=None):
    if not isinstance(action, str) or not action.strip():
        raise ValueError("action must be a non-empty permission action identifier")
    if not isinstance(policy, dict):
        raise TypeError("policy must be a permissions dictionary")
    denied, approval_required, allowed = (
        policy.get("deny", []), policy.get("approval_required", []), policy.get("allow", [])
    )
    if not all(isinstance(items, list) for items in (denied, approval_required, allowed)):
        raise TypeError("permissions allow, deny and approval_required must be lists")
    if action in denied:
        raise PermissionError("Action denied by Engineer policy: " + action)
    if action in approval_required:
        if approval_provider is None or approval_provider(action, task or {}) is not True:
            raise PermissionError("Explicit approval required for protected action: " + action)
        return True
    if action not in allowed:
        raise PermissionError("Action is outside granted domain permissions: " + action)
    return True


def execute(payload, policy, execution_result, approval_provider=None):
    """Validate action categories and evidence; actual MCP execution belongs to the connected IDE AI Agent."""
    if not isinstance(payload, dict):
        raise TypeError("payload must be a dictionary")
    if not isinstance(execution_result, dict):
        raise TypeError("connected IDE AI Agent must return structured execution evidence")
    task = payload.get("task", {})
    if not isinstance(task, dict):
        raise TypeError("payload.task must be a dictionary")
    requested = task.get("requested_actions", [])
    if not isinstance(requested, list):
        raise TypeError("task.requested_actions must be a list of permission action identifiers")
    for action in requested:
        authorize_action(action, policy, approval_provider, task)
    status = execution_result.get("status")
    if status in {"APPROVAL_REQUIRED", "BLOCKED"}:
        return {
            "status": "BLOCKED", "summary": "Connected MCP host operation did not execute",
            "evidence": [execution_result],
            "limitations": [execution_result.get("message", "Permission or host capability blocked execution")]
        }
    if status not in {"PASS", "FAIL", "PARTIAL", "NO_CHANGE", "BLOCKED"}:
        raise ValueError("execution_result.status is missing or invalid")
    return execution_result
