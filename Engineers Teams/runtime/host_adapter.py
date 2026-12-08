"""Provider-neutral loader for an explicitly installed host runtime adapter."""
from __future__ import annotations
import importlib
import os
import shutil
import json
from pathlib import Path
from dataclasses import dataclass
from typing import Any

PROVIDER_COMMANDS = {
    "opencode": "opencode", "cline": "cline", "aider": "aider",
    "codex": "codex", "gemini-cli": "gemini", "copilot": "gh",
    "cursor": "cursor",
}
REQUIRED_METHODS = ("probe", "dispatch", "wait", "get_output")

@dataclass
class AdapterResult:
    adapter: Any | None
    provider: str
    detected: bool
    status: str
    reason: str


def detect_provider() -> dict[str, Any]:
    config_path = Path(__file__).resolve().parent / "host_adapter.json"
    config = {}
    if config_path.is_file():
        try: config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError): config = {}
    configured = os.environ.get("ENGINEER_AGENT_PROVIDER", "").strip() or str(config.get("provider", "")).strip()
    if configured.casefold() == "auto": configured = ""
    adapter_module = os.environ.get("ENGINEER_AGENT_ADAPTER", "").strip() or str(config.get("adapter_module", "")).strip()
    found = {name: shutil.which(command) for name, command in PROVIDER_COMMANDS.items()}
    installed = [name for name, path in found.items() if path]
    provider = configured or (installed[0] if len(installed) == 1 else "unknown")
    return {
        "provider": provider,
        "configured_adapter_module": adapter_module or None,
        "detected_cli": installed,
        "cli_paths": {name: path for name, path in found.items() if path},
        "ambiguous_cli_detection": not configured and len(installed) > 1,
    }


def load_adapter(context: dict[str, Any] | None = None) -> AdapterResult:
    detection = detect_provider()
    module_name = detection["configured_adapter_module"]
    if not module_name and detection["provider"] not in ("unknown", "auto"):
        module_name = "runtime.adapters." + detection["provider"].replace("-", "_") + "_adapter"
    if not module_name:
        provider = detection["provider"]
        if detection["ambiguous_cli_detection"]:
            return AdapterResult(None, provider, True, "BLOCKED", "Multiple provider CLIs detected; set ENGINEER_AGENT_PROVIDER and ENGINEER_AGENT_ADAPTER explicitly.")
        if detection["detected_cli"]:
            return AdapterResult(None, provider, True, "BLOCKED", "Provider CLI detected, but no verified runtime adapter is installed. CLI presence alone does not provide session dispatch or retrievable output.")
        return AdapterResult(None, provider, False, "BLOCKED", "No supported provider runtime adapter configured. Set ENGINEER_AGENT_ADAPTER to a host integration module.")
    try:
        module = importlib.import_module(module_name)
        factory = getattr(module, "create_adapter", None)
        adapter = factory(context or {}) if callable(factory) else getattr(module, "adapter", None)
        if adapter is None:
            raise TypeError("Adapter module must expose create_adapter(context) or adapter")
        missing = [name for name in REQUIRED_METHODS if not callable(getattr(adapter, name, None))]
        if missing:
            raise TypeError("Adapter missing required methods: " + ", ".join(missing))
        provider = str(getattr(adapter, "provider_name", detection["provider"]))
        return AdapterResult(adapter, provider, True, "LOADED", "Host adapter module loaded; live probe is still required.")
    except Exception as exc:
        return AdapterResult(None, detection["provider"], bool(detection["detected_cli"]), "BLOCKED", f"No working provider adapter ({module_name}): {type(exc).__name__}: {exc}")
