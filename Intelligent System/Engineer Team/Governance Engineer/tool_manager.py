"""Discover tools and request installations through the connected IDE-agent adapter."""
def discover_tools(adapter, task, role, domain):
    discover = getattr(adapter, "discover_tools", None)
    if not callable(discover):
        return []
    result = discover({"task": task, "engineer": role, "domain": domain})
    if result is None:
        return []
    if not isinstance(result, list):
        raise TypeError("discover_tools must return a list")
    return result

def install_tool(adapter, tool, scope, policy, approval_provider=None, task=None):
    if scope not in {"project", "user", "system", "global"}:
        raise ValueError("invalid installation scope")
    if scope in {"system", "global"}:
        try:
            from .execution import authorize_action
        except ImportError:
            from execution import authorize_action
        authorize_action("system_wide_or_global_tool_installation", policy, approval_provider, task)
    installer = getattr(adapter, "install_tool", None)
    if not callable(installer):
        raise RuntimeError("Agent adapter does not expose tool installation")
    return installer({"tool": tool, "scope": scope, "reason": "Required by domain task"})
