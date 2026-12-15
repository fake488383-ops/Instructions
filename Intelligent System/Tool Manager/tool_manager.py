"""Central shared tool registry and lifecycle manager for all Engineers."""
from __future__ import annotations
import json, os, tempfile, threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

DEFAULT_REGISTRY = Path(__file__).resolve().parent / "registry.json"
_LOCK = threading.RLock()


def _now():
    return datetime.now(timezone.utc)


def _stamp(value=None):
    return (value or _now()).isoformat()


def _parse(value):
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def _name(tool):
    if isinstance(tool, str):
        return tool.strip()
    if isinstance(tool, dict):
        for key in ("name", "id", "tool", "package"):
            if isinstance(tool.get(key), str) and tool[key].strip():
                return tool[key].strip()
    return ""


def _version(tool):
    return str(tool.get("version", "")).strip() if isinstance(tool, dict) else ""


def _key(tool):
    return _name(tool).casefold() + "@" + _version(tool).casefold()


class ToolManager:
    def __init__(self, adapter=None, registry_path=DEFAULT_REGISTRY):
        self.adapter = adapter
        self.registry_path = Path(registry_path)

    def _read(self):
        if not self.registry_path.exists():
            return {"schema_version": 3, "policy": {"inactive_days": 30, "permanent_use_threshold": 5}, "tools": {}}
        data = json.loads(self.registry_path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("tools"), dict):
            raise ValueError("Central tool registry has an invalid structure")
        data.setdefault("schema_version", 3)
        data["schema_version"] = 3
        policy = data.setdefault("policy", {})
        policy["inactive_days"] = 30
        policy.setdefault("permanent_use_threshold", 5)
        policy.pop("temporary_days", None)
        policy.pop("unused_days", None)
        return data

    def _write(self, data):
        self.registry_path.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary = tempfile.mkstemp(prefix="tool-registry-", suffix=".tmp", dir=str(self.registry_path.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(data, stream, indent=2, sort_keys=True)
                stream.write("\n")
            os.replace(temporary, self.registry_path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    def discover_tools(self, task, role, domain):
        discover = getattr(self.adapter, "discover_tools", None)
        if not callable(discover):
            return []
        items = discover({"task": task, "engineer": role, "domain": domain}) or []
        if not isinstance(items, list):
            raise TypeError("Agent adapter discover_tools must return a list")
        unique = {_key(item): item for item in items if _name(item)}
        with _LOCK:
            registry = self._read()
            for key, item in unique.items():
                entry = registry["tools"].setdefault(key, {
                    "name": _name(item), "version": _version(item), "requested_by": [],
                    "active_dependents": [], "status": "discovered", "retention": "standard",
                    "first_seen": _stamp(), "use_count": 0, "install_count": 0
                })
                entry.setdefault("requested_by", [])
                if role not in entry["requested_by"]:
                    entry["requested_by"].append(role)
            self._write(registry)
        return list(unique.values())

    def _verify_installed(self, tool):
        """Require live host inventory; optionally run an adapter health check."""
        inventory_fn = getattr(self.adapter, "list_installed_tools", None)
        if not callable(inventory_fn):
            return {"status": "NOT_AVAILABLE", "verified": False,
                    "reason": "Agent adapter does not expose live list_installed_tools inventory."}
        inventory = inventory_fn()
        if not isinstance(inventory, list):
            return {"status": "INVALID_INVENTORY", "verified": False,
                    "reason": "Agent adapter list_installed_tools must return a list."}
        wanted_name, wanted_version = _name(tool).casefold(), _version(tool).casefold()
        matches = [item for item in inventory if _name(item).casefold() == wanted_name
                   and (not wanted_version or _version(item).casefold() == wanted_version)]
        if not matches:
            return {"status": "NOT_CONFIRMED", "verified": False,
                    "reason": "Requested tool/version was not found in live installed-tool inventory.",
                    "inventory_count": len(inventory)}
        health_fn = getattr(self.adapter, "verify_tool", None)
        if callable(health_fn):
            health = health_fn({"tool": tool, "manager": "central"})
            if not isinstance(health, dict) or health.get("status") not in {"verified", "success", "passed"}:
                return {"status": "HEALTH_CHECK_FAILED", "verified": False,
                        "reason": "Adapter tool health verification did not return a verified success.",
                        "health_result": health}
            return {"status": "VERIFIED", "verified": True,
                    "installed_tool": matches[0], "health_result": health}
        return {"status": "VERIFIED", "verified": True, "installed_tool": matches[0],
                "health_check": "NOT_PROVIDED; live inventory match confirmed."}

    def install_tool(self, tool, scope, policy, approval_provider=None, task=None):
        if scope not in {"project", "user", "system", "global"}:
            raise ValueError("invalid installation scope")
        if not _name(tool):
            raise ValueError("tool name is required")
        if scope in {"system", "global"}:
            _authorize_action("system_wide_or_global_tool_installation", policy, approval_provider, task)
        installer = getattr(self.adapter, "install_tool", None)
        if not callable(installer):
            raise RuntimeError("Agent adapter does not expose tool installation")
        result = installer({"tool": tool, "scope": scope, "manager": "central", "deduplicate": True})
        successful = isinstance(result, dict) and result.get("status") in {"installed", "success", "already_installed"}
        if not successful:
            return {"status": "INSTALL_FAILED", "install_result": result,
                    "verification": {"status": "SKIPPED", "verified": False}}
        verification = self._verify_installed(tool)
        if not verification.get("verified"):
            return {"status": "VERIFICATION_FAILED", "install_result": result,
                    "verification": verification}
        key = _key(tool)
        with _LOCK:
            registry = self._read()
            entry = registry["tools"].setdefault(key, {"name": _name(tool), "version": _version(tool), "requested_by": [], "use_count": 0, "install_count": 0, "retention": "standard"})
            entry["install_count"] = int(entry.get("install_count", 0)) + 1
            entry.update({"scope": scope, "status": "verified", "installed_at": entry.get("installed_at", _stamp()), "last_installed": _stamp(), "last_used": _stamp(), "verified_at": _stamp()})
            engineer = (task or {}).get("engineer")
            if engineer and engineer not in entry.setdefault("requested_by", []):
                entry["requested_by"].append(engineer)
            self._write(registry)
        return {"status": "VERIFIED", "install_result": result, "verification": verification}

    def record_usage(self, tool, role, task_id=None, project_id=None):
        """Record a completed successful tool use; call only after success is confirmed."""
        if not _name(tool):
            raise ValueError("tool name is required")
        key = _key(tool)
        with _LOCK:
            registry = self._read()
            entry = registry["tools"].setdefault(key, {"name": _name(tool), "version": _version(tool), "requested_by": [], "use_count": 0, "install_count": 0, "retention": "standard", "first_seen": _stamp()})
            entry["last_used"] = _stamp()
            entry["use_count"] = int(entry.get("use_count", 0)) + 1
            entry.setdefault("requested_by", [])
            if role and role not in entry["requested_by"]:
                entry["requested_by"].append(role)
            if task_id:
                entry["last_task_id"] = task_id
            if role:
                engineers = entry.setdefault("successful_usage_engineers", [])
                if role not in engineers:
                    engineers.append(role)
            if project_id:
                projects = entry.setdefault("successful_usage_projects", [])
                if project_id not in projects:
                    projects.append(project_id)
            threshold = int(registry.get("policy", {}).get("permanent_use_threshold", 5))
            distinct_contexts = max(
                len(entry.get("successful_usage_engineers", [])),
                len(entry.get("successful_usage_projects", []))
            )
            if (entry.get("retention") not in {"core", "permanent"}
                    and int(entry.get("use_count", 0)) >= threshold
                    and distinct_contexts >= 2):
                entry.update({
                    "retention": "permanent",
                    "pinned": True,
                    "pin_reason": "Automatically promoted after reaching the successful-use threshold across at least 2 Engineers or projects"
                })
            elif entry.get("retention") not in {"core", "permanent"}:
                entry["retention"] = "standard"
            self._write(registry)
            return dict(entry)

    def pin_tool(self, tool, reason="Mandatory core tool"):
        if not _name(tool):
            raise ValueError("tool name is required")
        with _LOCK:
            registry = self._read()
            entry = registry["tools"].setdefault(_key(tool), {"name": _name(tool), "version": _version(tool), "requested_by": [], "use_count": 0})
            entry.update({"retention": "core", "pinned": True, "pin_reason": reason})
            self._write(registry)
            return dict(entry)

    def audit(self):
        registry = self._read()
        names = ("discover_tools", "install_tool", "list_installed_tools", "check_tool_updates", "update_tool", "list_installed_tools", "check_tool_dependencies", "uninstall_tool", "get_tool_storage")
        capabilities = {name: callable(getattr(self.adapter, name, None)) for name in names}
        missing = [name for name, ok in capabilities.items() if not ok]
        return {"status": "PASS" if not missing else "PARTIAL",
                "registered_tools": len(registry["tools"]),
                "adapter_capabilities": capabilities,
                "missing_adapter_capabilities": missing,
                "live_operations_verified": False,
                "note": "Adapter capability discovery is not proof of successful live installation, update, inventory, or cleanup."}

    def check_updates(self):
        checker = getattr(self.adapter, "check_tool_updates", None)
        if not callable(checker):
            return {"status": "NOT_AVAILABLE", "updates": []}
        result = checker(self._read()["tools"])
        if not isinstance(result, list):
            raise TypeError("Adapter update check must return a list")
        return {"status": "CHECKED", "updates": result}

    def update_tool(self, tool, scope, policy, approval_provider=None, task=None):
        if scope not in {"project", "user", "system", "global"}:
            raise ValueError("invalid installation scope")
        if scope in {"system", "global"}:
            _authorize_action("system_wide_or_global_tool_update", policy, approval_provider, task)
        updater = getattr(self.adapter, "update_tool", None)
        if not callable(updater):
            raise RuntimeError("Agent adapter does not expose tool updates")
        result = updater({"tool": tool, "scope": scope, "manager": "central", "check_compatibility": True, "preserve_rollback": True})
        if not isinstance(result, dict) or result.get("status") not in {"updated", "success", "already_current"}:
            return {"status": "UPDATE_FAILED", "update_result": result,
                    "verification": {"status": "SKIPPED", "verified": False}}
        verification = self._verify_installed(tool)
        if not verification.get("verified"):
            return {"status": "VERIFICATION_FAILED", "update_result": result,
                    "verification": verification}
        key = _key(tool)
        with _LOCK:
            registry = self._read()
            if key in registry["tools"]:
                registry["tools"][key].update({"last_updated": _stamp(), "verified_at": _stamp(), "status": "verified"})
                self._write(registry)
        return {"status": "VERIFIED", "update_result": result, "verification": verification}

    def plan_cleanup(self, now=None):
        current = now or _now()
        registry = self._read()
        policy = registry.get("policy", {})
        candidates, protected = [], []
        for key, entry in registry["tools"].items():
            if entry.get("pinned") or entry.get("retention") in {"core", "permanent"}:
                protected.append({"key": key, "reason": "core_or_pinned"})
                continue
            if entry.get("active_dependents"):
                protected.append({"key": key, "reason": "active_dependencies"})
                continue
            last = _parse(entry.get("last_used") or entry.get("installed_at") or entry.get("first_seen"))
            if last is None:
                protected.append({"key": key, "reason": "missing_activity_timestamp"})
                continue
            age = max(0, (current - last).days)
            threshold = int(policy.get("inactive_days", 30))
            if age >= threshold:
                candidates.append({"key": key, "name": entry.get("name"), "version": entry.get("version", ""),
                                   "scope": entry.get("scope", "unknown"), "inactive_days": age})
        return {"status": "DRY_RUN", "candidates": candidates, "protected": protected,
                "policy": {"inactive_days": int(policy.get("inactive_days", 30)), "permanent_use_threshold": int(policy.get("permanent_use_threshold", 5))}}

    def cleanup(self, execute=False, approval_provider=None, policy=None, now=None):
        plan = self.plan_cleanup(now)
        if not execute:
            return plan
        remover = getattr(self.adapter, "uninstall_tool", None)
        inventory_fn = getattr(self.adapter, "list_installed_tools", None)
        dependency_fn = getattr(self.adapter, "check_tool_dependencies", None)
        if not callable(remover) or not callable(inventory_fn) or not callable(dependency_fn):
            raise RuntimeError("Safe cleanup requires uninstall_tool, list_installed_tools, and check_tool_dependencies adapter capabilities")
        inventory = inventory_fn()
        if not isinstance(inventory, list):
            raise TypeError("Agent adapter list_installed_tools must return a list")
        installed_keys = {_key(tool) for tool in inventory if _name(tool)}
        removed, blocked = [], []
        for item in plan["candidates"]:
            scope = item["scope"]
            if scope not in {"project", "user", "system", "global"}:
                blocked.append({"key": item["key"], "reason": "unknown_scope"})
                continue
            if item["key"] not in installed_keys:
                blocked.append({"key": item["key"], "reason": "not_confirmed_in_live_inventory"})
                continue
            try:
                dependency_state = dependency_fn(item)
                if not isinstance(dependency_state, dict) or dependency_state.get("safe_to_remove") is not True:
                    blocked.append({"key": item["key"], "reason": "dependencies_not_proven_safe"})
                    continue
                action = "remove_unused_project_tool" if scope == "project" else "remove_user_or_system_tool"
                _authorize_action(action, policy or {}, approval_provider, item)
                result = remover({"tool": item, "scope": scope, "manager": "central",
                                  "verify_no_dependents": True, "backup_or_rollback": True})
                if not isinstance(result, dict) or result.get("status") != "removed" or result.get("rollback_ready") is not True:
                    blocked.append({"key": item["key"], "reason": "removal_or_rollback_not_confirmed"})
                    continue
                with _LOCK:
                    registry = self._read()
                    registry["tools"].pop(item["key"], None)
                    self._write(registry)
                removed.append({"key": item["key"], "result": result})
            except PermissionError as exc:
                blocked.append({"key": item["key"], "reason": str(exc)})
        return {"status": "COMPLETED" if not blocked else "PARTIAL", "removed": removed, "blocked": blocked, "plan": plan}

    def improvement_proposals(self):
        audit = self.audit()
        proposals = [{"area": "adapter", "proposal": "Implement and live-verify missing adapter capability: " + name}
                     for name in audit["missing_adapter_capabilities"]]
        proposals.append({"area": "self_improvement", "proposal": "Route approved manager improvements through Engineers, IDE Agent, and both QA stages; never self-deploy untested code."})
        return proposals


def _authorize_action(action, policy, approval_provider=None, task=None):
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
