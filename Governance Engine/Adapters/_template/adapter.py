"""Host bridge wrapper for a detected coding-agent runtime.

The host Agent generates bridge.py only from interfaces it can actually access.
This wrapper is provider-neutral; it does not invent APIs or simulate sessions.
"""
from __future__ import annotations
import importlib.util
from pathlib import Path
from typing import Any

REQUIRED_METHODS = (
    "discover_runtime", "report_runtime_version",
    "report_supported_agent_dispatch", "dispatch_real_agent_session",
    "retrieve_session_status", "retrieve_session_output",
)

class HostBridgeAdapter:
    """Delegate to the provider-specific bridge generated from real host APIs."""
    def __init__(self, config: dict[str, Any]):
        bridge_name = config.get("bridge_module", "bridge.py")
        if not isinstance(bridge_name, str) or not bridge_name.strip():
            raise RuntimeError("config.bridge_module must name a provider bridge file.")
        provider_dir = Path(__file__).resolve().parent
        bridge_path = (provider_dir / bridge_name).resolve()
        try:
            bridge_path.relative_to(provider_dir)
        except ValueError as exc:
            raise RuntimeError("Provider bridge must remain inside its adapter directory.") from exc
        if not bridge_path.is_file():
            raise RuntimeError(f"Provider bridge is missing: {bridge_path}")
        spec = importlib.util.spec_from_file_location(
            f"governance_host_bridge_{provider_dir.name.replace('-', '_')}", bridge_path
        )
        if spec is None or spec.loader is None:
            raise RuntimeError("Unable to load provider bridge module.")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        create_bridge = getattr(module, "create_bridge", None)
        if not callable(create_bridge):
            raise RuntimeError("bridge.py must expose create_bridge(config).")
        self.bridge = create_bridge(config)
        missing = [name for name in REQUIRED_METHODS
                   if not callable(getattr(self.bridge, name, None))]
        if missing:
            raise RuntimeError("Provider bridge is missing required methods: " + ", ".join(missing))

    def discover_runtime(self) -> dict[str, Any]:
        return self.bridge.discover_runtime()
    def report_runtime_version(self) -> dict[str, Any]:
        return self.bridge.report_runtime_version()
    def report_supported_agent_dispatch(self) -> dict[str, Any]:
        return self.bridge.report_supported_agent_dispatch()
    def dispatch_real_agent_session(self, role_id: str, work_item: dict[str, Any]) -> dict[str, Any]:
        return self.bridge.dispatch_real_agent_session(role_id, work_item)
    def retrieve_session_status(self, runtime_session_id: str) -> dict[str, Any]:
        return self.bridge.retrieve_session_status(runtime_session_id)
    def retrieve_session_output(self, runtime_session_id: str) -> dict[str, Any]:
        return self.bridge.retrieve_session_output(runtime_session_id)
    def recover_connection(self, action: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        """Run only an explicitly advertised, provider-implemented safe recovery action."""
        recover = getattr(self.bridge, "recover_connection", None)
        if not callable(recover):
            return {"status": "UNSUPPORTED", "action": action}
        result = recover(action, dict(context or {}))
        return result if isinstance(result, dict) else {"status": "INVALID_RESPONSE", "action": action}

def create_adapter(config: dict[str, Any]) -> HostBridgeAdapter:
    return HostBridgeAdapter(dict(config or {}))
