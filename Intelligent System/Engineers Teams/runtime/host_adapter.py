"""Provider-neutral loader for an explicitly identified host runtime adapter."""
from __future__ import annotations

import importlib
import json
import os
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

# CLI paths are collected for diagnostics only. They never identify the active host.
PROVIDER_COMMANDS = {
    "opencode": "opencode",
    "cline": "cline",
    "aider": "aider",
    "codex": "codex",
    "gemini-cli": "gemini",
    "copilot": "gh",
    "cursor": "cursor",
    "kilo": "kilo",
    "antigravity": "antigravity",
    "claude-code": "claude",
    "roo-code": "roo",
}
REQUIRED_METHODS = ("probe", "dispatch", "wait", "get_output")


@dataclass
class AdapterResult:
    adapter: Any | None
    provider: str
    detected: bool
    status: str
    reason: str


def detect_provider(context: dict[str, Any] | None = None) -> dict[str, Any]:
    """Resolve provider identity only from explicit host context/configuration.

    Installed command-line tools are reported as diagnostics and are never used
    to guess which AI agent owns the current interactive session.
    """
    context = context or {}
    config_path = Path(__file__).resolve().parent / "host_adapter.json"
    config: dict[str, Any] = {}
    if config_path.is_file():
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            config = {}

    configured = (
        os.environ.get("ENGINEER_AGENT_PROVIDER", "").strip()
        or str(context.get("active_host_provider", "")).strip()
        or str(context.get("provider", "")).strip()
        or str(config.get("provider", "")).strip()
    )
    if configured.casefold() in ("", "auto", "unknown", "not_detected"):
        configured = ""

    adapter_module = (
        os.environ.get("ENGINEER_AGENT_ADAPTER", "").strip()
        or str(context.get("adapter_module", "")).strip()
        or str(config.get("adapter_module", "")).strip()
    )

    found = {name: shutil.which(command) for name, command in PROVIDER_COMMANDS.items()}
    installed = [name for name, path in found.items() if path]
    return {
        "provider": configured or "unknown",
        "configured_adapter_module": adapter_module or None,
        "provider_source": (
            "environment"
            if os.environ.get("ENGINEER_AGENT_PROVIDER", "").strip()
            else "host_context"
            if context.get("active_host_provider") or context.get("provider")
            else "configuration"
            if configured
            else "not_identified"
        ),
        "detected_cli": installed,
        "cli_paths": {name: path for name, path in found.items() if path},
        "ambiguous_cli_detection": not configured and len(installed) > 1,
    }


def load_adapter(context: dict[str, Any] | None = None) -> AdapterResult:
    detection = detect_provider(context)
    provider = detection["provider"]
    module_name = detection["configured_adapter_module"]

    if not module_name and provider not in ("unknown", "auto"):
        module_name = "runtime.adapters." + provider.replace("-", "_") + "_adapter"

    if not module_name:
        if provider == "unknown" and detection["detected_cli"]:
            reason = (
                "The active AI host is not identified. CLI tools were found, but installed "
                "commands cannot identify the current interactive host session. The active "
                "agent must supply ENGINEER_AGENT_PROVIDER or explicit host context."
            )
        else:
            reason = (
                "No active host provider/adapter is configured. Identify the current host "
                "from its native runtime context and configure ENGINEER_AGENT_PROVIDER plus "
                "a documented provider adapter; do not infer identity from CLI presence."
            )
        return AdapterResult(None, provider, provider != "unknown", "BLOCKED", reason)

    try:
        module = importlib.import_module(module_name)
        factory = getattr(module, "create_adapter", None)
        adapter = factory(context or {}) if callable(factory) else getattr(module, "adapter", None)
        if adapter is None:
            raise TypeError("Adapter module must expose create_adapter(context) or adapter")
        missing = [name for name in REQUIRED_METHODS if not callable(getattr(adapter, name, None))]
        if missing:
            raise TypeError("Adapter missing required methods: " + ", ".join(missing))
        adapter_provider = str(getattr(adapter, "provider_name", provider))
        if provider != "unknown" and adapter_provider.casefold() != provider.casefold():
            raise TypeError(
                f"Adapter provider mismatch: configured {provider!r}, module reports {adapter_provider!r}"
            )
        return AdapterResult(
            adapter,
            adapter_provider,
            True,
            "LOADED",
            "Adapter module loaded; a fresh live probe and session verification are still required.",
        )
    except Exception as exc:
        return AdapterResult(
            None,
            provider,
            provider != "unknown",
            "BLOCKED",
            f"Provider adapter unavailable ({module_name}): {type(exc).__name__}: {exc}",
        )
