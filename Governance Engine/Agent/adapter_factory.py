"""Fail-closed factory for connecting supported AI-agent host adapters.

The factory does not pretend that reading AGENTS.md creates a host connection.
A host-specific adapter must expose the canonical protocol and prove a real
runtime handshake before the connection is reported as CONNECTED.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import os
import re
import shutil
import tempfile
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

    def ensure_adapter(
        self,
        provider_id: str,
        *,
        bridge_source: str | None = None,
        provider_version: str | None = None,
        execution_mode: str | None = None,
        display_name: str | None = None,
        capabilities: dict[str, bool] | None = None,
        independent_sessions_supported: bool = False,
        config: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Create a provider adapter once from a real host-supplied bridge, or reuse it.

        The active host generates bridge_source from documented interfaces it can
        actually call. This method scaffolds files only; CONNECTED still requires
        connect() and live smoke execution. Existing provider folders are never
        overwritten.
        """
        if not isinstance(provider_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", provider_id):
            raise AdapterFactoryError("provider_id must be a lowercase, path-safe identifier.")
        if not self.adapters_root.is_dir():
            raise AdapterFactoryError("Governance Engine/Adapters is missing; preserve the existing framework layout.")
        provider_dir = self.adapters_root / provider_id
        existing = next((item for item in self.discover()
                         if item["provider_id"] == provider_id), None)
        if existing is not None:
            return {
                "status": "REUSED",
                "provider_id": provider_id,
                "adapter_directory": str(Path(existing["manifest_path"]).parent),
                "connected": False,
                "reason": "Existing adapter reused; live connection must be verified separately.",
            }
        if provider_dir.exists():
            diagnosis = self.diagnose_provider(provider_id)
            if diagnosis.get("stage") == "ADAPTER_ENTRYPOINT" and diagnosis.get("status") == "BROKEN":
                repaired = self.repair_generated_wrapper(provider_id)
                return {
                    **repaired,
                    "connected": False,
                    "verification_required": ["live handshake", "real dispatch", "completed status", "retrievable output"],
                }
            raise AdapterFactoryError(
                f"Provider directory already exists but is not safely repairable: {provider_dir}. "
                f"Diagnosis: {diagnosis}. Preserve existing provider files; do not create a duplicate."
            )
        if not isinstance(bridge_source, str) or not bridge_source.strip():
            raise AdapterFactoryError("A real provider bridge source generated from documented host APIs is required.")
        try:
            parsed = ast.parse(bridge_source, filename="bridge.py")
            compile(parsed, "bridge.py", "exec")
        except SyntaxError as exc:
            raise AdapterFactoryError(f"Provider bridge source is invalid: {exc}") from exc
        if not any(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                   and node.name == "create_bridge" for node in parsed.body):
            raise AdapterFactoryError("bridge.py must define create_bridge(config) at module level.")
        if not isinstance(provider_version, str) or not provider_version.strip():
            raise AdapterFactoryError("provider_version must be supplied by the detected host.")
        if execution_mode not in {"native-tools", "cli", "http-api", "sdk"}:
            raise AdapterFactoryError("execution_mode must identify a supported integration mode.")
        if not isinstance(independent_sessions_supported, bool):
            raise AdapterFactoryError("independent_sessions_supported must be a boolean.")
        config_data = dict(config or {})
        if not isinstance(config_data, dict):
            raise AdapterFactoryError("Adapter config must be an object.")

        def reject_embedded_secrets(value: Any, location: str = "config") -> None:
            if isinstance(value, dict):
                for key, nested in value.items():
                    key_text = str(key).lower()
                    sensitive = any(token in key_text for token in
                                    ("password", "secret", "api_key", "access_token", "auth_token"))
                    if sensitive and not key_text.endswith(("_env", "_env_var", "_environment_variable")):
                        raise AdapterFactoryError(
                            f"Credential-like config field is forbidden in repository data: {location}.{key}. "
                            "Use the host secret store or an environment-variable reference."
                        )
                    reject_embedded_secrets(nested, f"{location}.{key}")
            elif isinstance(value, list):
                for index, nested in enumerate(value):
                    reject_embedded_secrets(nested, f"{location}[{index}]")

        reject_embedded_secrets(config_data)
        allowed_capabilities = {
            "discover_runtime", "report_runtime_version", "report_supported_agent_dispatch",
            "dispatch_real_agent_session", "retrieve_session_status", "retrieve_session_output",
            "cancel_session", "stream_events", "parallel_dispatch",
        }
        capability_data = {name: False for name in allowed_capabilities}
        for name, value in dict(capabilities or {}).items():
            if name not in allowed_capabilities or not isinstance(value, bool):
                raise AdapterFactoryError(f"Invalid or unsupported capability declaration: {name!r}.")
            capability_data[name] = value

        template_root = self.adapters_root / "_template"
        adapter_template = template_root / "adapter.py"
        manifest_template = template_root / "manifest.template.json"
        if not adapter_template.is_file() or not manifest_template.is_file():
            raise AdapterFactoryError("Canonical adapter templates are missing; no placeholder adapter will be created.")
        try:
            template_data = json.loads(manifest_template.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise AdapterFactoryError(f"Unable to read canonical adapter manifest template: {exc}") from exc
        manifest = {
            **template_data,
            "schema_version": "1.0.0",
            "provider_id": provider_id,
            "display_name": display_name or provider_id,
            "provider_version": provider_version,
            "adapter_entrypoint": "adapter.py",
            "config": {**config_data, "bridge_module": "bridge.py"},
            "execution": {
                "mode": execution_mode,
                "independent_sessions_supported": independent_sessions_supported,
            },
            "capabilities": capability_data,
            "verification": {
                "verified_at": "NOT VERIFIED",
                "status": "NOT RUN",
                "smoke_test": {
                    "status": "NOT RUN",
                    "session_ids": [],
                    "outputs_retrieved": False,
                    "statuses_retrieved": False,
                },
                "evidence": [],
            },
        }
        staging = Path(tempfile.mkdtemp(prefix=f".{provider_id}-bootstrap-", dir=self.adapters_root))
        created = False
        try:
            shutil.copyfile(adapter_template, staging / "adapter.py")
            (staging / "bridge.py").write_text(bridge_source, encoding="utf-8")
            (staging / "runtime_capabilities.json").write_text(
                json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            os.replace(staging, provider_dir)
            created = True
            self.load(provider_id)  # Protocol/import validation only; no provider call here.
            return {
                "status": "CREATED_NOT_CONNECTED",
                "provider_id": provider_id,
                "adapter_directory": str(provider_dir),
                "connected": False,
                "verification_required": ["live handshake", "real dispatch", "completed status", "retrievable output"],
            }
        except Exception:
            if staging.exists():
                shutil.rmtree(staging, ignore_errors=True)
            if created and provider_dir.exists():
                shutil.rmtree(provider_dir, ignore_errors=True)
            raise

    def diagnose_provider(self, provider_id: str | None) -> dict[str, Any]:
        """Return actionable adapter diagnostics without treating inspection as connectivity."""
        if not isinstance(provider_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", provider_id):
            return {"stage": "HOST_DISCOVERY", "status": "BLOCKED",
                    "cause": "Active provider identity is missing or not a safe provider identifier.",
                    "automatic_action": "Use the host's documented provider identity; do not infer a provider name."}
        if not provider_id:
            return {"stage": "HOST_DISCOVERY", "status": "BLOCKED",
                    "cause": "Active provider identity was not supplied by the host.",
                    "automatic_action": "Use the host's documented runtime identity interface."}
        provider_dir = self.adapters_root / provider_id
        if not provider_dir.exists():
            return {"stage": "ADAPTER_DISCOVERY", "status": "MISSING",
                    "cause": "No adapter directory exists for the active provider.",
                    "automatic_action": "Bootstrap only from a real host-generated bridge."}
        manifest_path = provider_dir / "runtime_capabilities.json"
        bridge_path = provider_dir / "bridge.py"
        wrapper_path = provider_dir / "adapter.py"
        if not manifest_path.is_file():
            return {"stage": "ADAPTER_MANIFEST", "status": "BROKEN",
                    "cause": "runtime_capabilities.json is missing.",
                    "automatic_action": "Restore only from verified host metadata; preserve bridge.py."}
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return {"stage": "ADAPTER_MANIFEST", "status": "BROKEN",
                    "cause": f"Manifest cannot be read: {type(exc).__name__}: {exc}",
                    "automatic_action": "Rebuild generated metadata from the canonical template and verified host metadata."}
        if manifest.get("provider_id") != provider_id:
            return {"stage": "ADAPTER_IDENTITY", "status": "MISMATCH",
                    "cause": "Manifest provider_id does not match its directory.",
                    "automatic_action": "Do not connect; reconcile provider identity without overwriting bridge code."}
        if not wrapper_path.is_file():
            return {"stage": "ADAPTER_ENTRYPOINT", "status": "BROKEN",
                    "cause": "Generated adapter.py wrapper is missing.",
                    "automatic_action": "Restore the canonical wrapper; keep provider bridge and manifest unchanged."}
        if not bridge_path.is_file():
            return {"stage": "HOST_BRIDGE", "status": "MISSING",
                    "cause": "Provider bridge.py is missing.",
                    "automatic_action": "Ask the active host to regenerate it from documented callable APIs."}
        entrypoint = manifest.get("adapter_entrypoint")
        if not isinstance(entrypoint, str) or not entrypoint.strip():
            return {"stage": "ADAPTER_ENTRYPOINT", "status": "BROKEN",
                    "cause": "Manifest adapter_entrypoint is invalid.",
                    "automatic_action": "Repair metadata from the canonical template; do not guess provider APIs."}
        return {"stage": "STRUCTURE", "status": "VALID",
                "cause": "Adapter files and provider identity are structurally valid.",
                "automatic_action": "Proceed to live handshake; structure is not connection proof."}

    def repair_generated_wrapper(self, provider_id: str) -> dict[str, Any]:
        """Restore only the canonical generated wrapper; never modify provider bridge/config."""
        provider_dir = self.adapters_root / provider_id
        manifest_path = provider_dir / "runtime_capabilities.json"
        bridge_path = provider_dir / "bridge.py"
        template = self.adapters_root / "_template" / "adapter.py"
        if not provider_dir.is_dir() or not manifest_path.is_file() or not bridge_path.is_file():
            raise AdapterFactoryError("Safe wrapper repair requires an existing provider folder, manifest and bridge.py.")
        if not template.is_file():
            raise AdapterFactoryError("Canonical adapter wrapper template is missing.")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("provider_id") != provider_id:
            raise AdapterFactoryError("Provider identity mismatch; refusing automatic repair.")
        target = provider_dir / "adapter.py"
        if target.is_file():
            raise AdapterFactoryError("Wrapper already exists; automatic repair would overwrite existing code.")
        shutil.copyfile(template, target)
        return {"status": "REPAIRED", "provider_id": provider_id,
                "repaired_asset": "adapter.py", "bridge_preserved": True,
                "manifest_preserved": True, "connected": False}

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
