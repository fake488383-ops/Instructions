"""Central shared tool registry and adapter gateway for all Engineers.

The registry stores metadata only. Tool binaries and environments are installed
by the connected IDE Agent in the appropriate runtime/project environment.
"""
from __future__ import annotations

import json
import os
import tempfile
import threading
from pathlib import Path
from typing import Any

DEFAULT_REGISTRY = Path(__file__).resolve().parent / "registry.json"
_LOCK = threading.RLock()


def _tool_name(tool: Any) -> str:
    if isinstance(tool, str):
        return tool.strip()
    if isinstance(tool, dict):
        for key in ("name", "id", "tool", "package"):
            value = tool.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
    return ""


def _tool_version(tool: Any) -> str:
    return str(tool.get("version", "")).strip() if isinstance(tool, dict) else ""


def _tool_key(tool: Any) -> str:
    name = _tool_name(tool).casefold()
    version = _tool_version(tool).casefold()
    return name + "@" + version


class ToolManager:
    """One registry and installation gateway shared by every Engineer."""

    def __init__(self, adapter: Any, registry_path: str | Path = DEFAULT_REGISTRY):
        self.adapter = adapter
        self.registry_path = Path(registry_path)

    def _read(self) -> dict[str, Any]:
        if not self.registry_path.exists():
            return {"schema_version": 1, "tools": {}}
        data = json.loads(self.registry_path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("tools"), dict):
            raise ValueError("Central tool registry has an invalid structure")
        return data

    def _write(self, data: dict[str, Any]) -> None:
        self.registry_path.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary = tempfile.mkstemp(
            prefix="tool-registry-", suffix=".tmp", dir=str(self.registry_path.parent)
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(data, stream, indent=2, sort_keys=True)
                stream.write("\n")
            os.replace(temporary, self.registry_path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    def discover_tools(self, task: dict[str, Any], role: str, domain: str) -> list[Any]:
        discover = getattr(self.adapter, "discover_tools", None)
        if not callable(discover):
            return []
        discovered = discover({"task": task, "engineer": role, "domain": domain})
        if discovered is None:
            discovered = []
        if not isinstance(discovered, list):
            raise TypeError("Agent adapter discover_tools must return a list")

        unique: dict[str, Any] = {}
        for item in discovered:
            name = _tool_name(item)
            if not name:
                continue
            unique.setdefault(_tool_key(item), item)

        with _LOCK:
            registry = self._read()
            for key, item in unique.items():
                entry = registry["tools"].setdefault(
                    key, {"name": _tool_name(item), "version": _tool_version(item),
                          "requested_by": [], "status": "discovered"}
                )
                if role not in entry["requested_by"]:
                    entry["requested_by"].append(role)
            self._write(registry)
        return list(unique.values())

    def install_tool(
        self,
        tool: Any,
        scope: str,
        policy: dict[str, Any],
        approval_provider=None,
        task: dict[str, Any] | None = None,
    ) -> Any:
        if scope not in {"project", "user", "system", "global"}:
            raise ValueError("invalid installation scope")
        action = "system_wide_or_global_tool_installation"
        if scope in {"system", "global"}:
            _authorize_action(action, policy, approval_provider, task)
        installer = getattr(self.adapter, "install_tool", None)
        if not callable(installer):
            raise RuntimeError("Agent adapter does not expose tool installation")

        # The adapter receives a shared, idempotent request so it can reuse an
        # existing compatible installation instead of installing duplicates.
        result = installer({
            "tool": tool,
            "scope": scope,
            "reason": "Required by an Engineer domain task",
            "manager": "central",
            "deduplicate": True,
        })
        name = _tool_name(tool)
        if name:
            key = _tool_key(tool)
            with _LOCK:
                registry = self._read()
                registry["tools"][key] = {
                    "name": name,
                    "version": _tool_version(tool),
                    "requested_by": list(dict.fromkeys(
                        registry["tools"].get(key, {}).get("requested_by", [])
                        + ([task.get("engineer")] if task and task.get("engineer") else [])
                    )),
                    "scope": scope,
                    "status": "installed" if not isinstance(result, dict)
                    else str(result.get("status", "installed")).lower(),
                }
                self._write(registry)
        return result


def _authorize_action(action, policy, approval_provider=None, task=None) -> bool:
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


def discover_tools(adapter, task, role, domain):
    return ToolManager(adapter).discover_tools(task, role, domain)


def install_tool(adapter, tool, scope, policy, approval_provider=None, task=None):
    return ToolManager(adapter).install_tool(tool, scope, policy, approval_provider, task)
