"""Fail-closed factory for connecting supported AI-agent host adapters.

The factory does not pretend that reading AGENTS.md creates a host connection.
A host-specific adapter must expose the canonical protocol and prove a real
runtime handshake before the connection is reported as CONNECTED.
"""
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
from typing import Any

REQUIRED_METHODS = (
    "discover_runtime",
    "report_runtime_version",
    "report_supported_agent_dispatch",
    "dispatch_real_agent_session",
    "retrieve_session_status",
    "retrieve_session_output",
)


class AdapterFactoryError(RuntimeError):
    """Raised when an adapter cannot be safely loaded or verified."""


class AdapterFactory:
    def __init__(self, workspace_root: str | Path):
        self.root = Path(workspace_root).expanduser().resolve()
        self.adapters_root = (self.root / "Governance Engine" / "Adapters").resolve()

    def discover(self) -> list[dict[str, Any]]:
        """Return structurally valid provider manifests; this is not connection proof."""
        found: list[dict[str, Any]] = []
        if not self.adapters_root.is_dir():
            return found
        for manifest_path in sorted(self.adapters_root.glob("*/runtime_capabilities.json")):
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                provider_id = manifest.get("provider_id")
                entrypoint = manifest.get("adapter_entrypoint")
                if not isinstance(provider_id, str) or not provider_id.strip():
                    continue
                if not isinstance(entrypoint, str) or not entrypoint.strip():
                    continue
                module_path = (manifest_path.parent / entrypoint).resolve()
                module_path.relative_to(manifest_path.parent.resolve())
                if not module_path.is_file():
                    continue
                found.append({
                    "provider_id": provider_id,
                    "manifest_path": str(manifest_path),
                    "module_path": str(module_path),
                    "status": "AVAILABLE_NOT_CONNECTED",
                })
            except (OSError, ValueError, json.JSONDecodeError):
                continue
        return found

    def load(self, provider_id: str, *, module_path: str | Path | None = None,
             config: dict[str, Any] | None = None) -> Any:
        """Load a provider adapter from its manifest or an explicitly supplied module."""
        if not provider_id or not provider_id.strip():
            raise AdapterFactoryError("provider_id is required")

        selected = Path(module_path).expanduser().resolve() if module_path else None
        manifest: dict[str, Any] = {}
        if selected is None:
            match = next((item for item in self.discover()
                          if item["provider_id"] == provider_id), None)
            if match is None:
                raise AdapterFactoryError(
                    f"No installed adapter for '{provider_id}'. A host-specific bridge is required."
                )
            selected = Path(match["module_path"])
            manifest_path = Path(match["manifest_path"]).resolve()
            if not self._is_inside(manifest_path, self.adapters_root):
                raise AdapterFactoryError("Adapter manifest must remain inside Governance Engine/Adapters.")
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                raise AdapterFactoryError(f"Unable to read adapter manifest: {exc}") from exc
            if manifest.get("provider_id") != provider_id:
                raise AdapterFactoryError("Adapter manifest provider_id does not match the requested provider.")

        if not selected.is_file():
            raise AdapterFactoryError(f"Adapter module does not exist: {selected}")
        if not self._is_inside(selected, self.adapters_root):
            raise AdapterFactoryError("Adapter module must remain inside Governance Engine/Adapters.")

        spec = importlib.util.spec_from_file_location(
            f"governance_adapter_{provider_id.replace('-', '_')}", selected
        )
        if spec is None or spec.loader is None:
            raise AdapterFactoryError("Unable to create adapter module loader.")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        create_adapter = getattr(module, "create_adapter", None)
        if not callable(create_adapter):
            raise AdapterFactoryError("Adapter module must expose create_adapter(config).")
        manifest_config = manifest.get("config", {})
        if not isinstance(manifest_config, dict):
            raise AdapterFactoryError("Adapter manifest config must be a JSON object.")
        effective_config = {**manifest_config, **dict(config or {})}
        adapter = create_adapter(effective_config)
        missing = [name for name in REQUIRED_METHODS if not callable(getattr(adapter, name, None))]
        if missing:
            raise AdapterFactoryError("Adapter does not implement required protocol methods: " + ", ".join(missing))
        return adapter

    def connect(self, adapter: Any) -> dict[str, Any]:
        """Perform a real provider handshake; never infer connectivity from files or CLI presence."""
        try:
            runtime = adapter.discover_runtime()
            version = adapter.report_runtime_version()
            dispatch = adapter.report_supported_agent_dispatch()
        except Exception as exc:
            return {"status": "FAILED", "connected": False, "reason": f"Runtime handshake failed: {exc}"}

        if not isinstance(runtime, dict) or runtime.get("available") is not True:
            return {"status": "NOT VERIFIED", "connected": False,
                    "reason": "Provider did not positively confirm an available runtime."}
        if not isinstance(dispatch, dict) or dispatch.get("supported") is not True:
            return {"status": "BLOCKED", "connected": False,
                    "reason": "Provider does not confirm real agent dispatch capability."}
        if not isinstance(version, dict) or not version.get("version"):
            return {"status": "NOT VERIFIED", "connected": False,
                    "reason": "Provider runtime version was not verified."}
        return {
            "status": "CONNECTED",
            "connected": True,
            "provider_id": runtime.get("provider_id"),
            "runtime_version": version.get("version"),
            "dispatch_capabilities": dispatch,
            "verification": "live adapter handshake",
        }

    def dispatch(self, adapter: Any, role_id: str, work_item: dict[str, Any]) -> dict[str, Any]:
        """Dispatch real work and require a runtime-issued session ID."""
        if not role_id or not isinstance(work_item, dict):
            raise AdapterFactoryError("role_id and a work_item object are required.")
        result = adapter.dispatch_real_agent_session(role_id, work_item)
        if not isinstance(result, dict):
            raise AdapterFactoryError("Adapter returned an invalid dispatch result.")
        session_id = result.get("runtime_session_id")
        if not isinstance(session_id, str) or not session_id.strip():
            raise AdapterFactoryError("Adapter did not return a real runtime session ID.")
        return result

    @staticmethod
    def _is_inside(path: Path, root: Path) -> bool:
        try:
            path.resolve().relative_to(root.resolve())
            return True
        except (OSError, ValueError):
            return False


def default_provider_id() -> str | None:
    """Optional host-provided provider identity; absence is not treated as a connection."""
    value = os.environ.get("GOVERNANCE_AGENT_PROVIDER", "").strip()
    return value or None
