"""OpenCode background-service adapter for independent Engineer sessions.

The CLI adapter spawns a fresh ``opencode run`` process, which is subject to the
provider's per-process free-tier limit. The active host already owns an
authorized provider connection inside the running OpenCode background service,
so this adapter dispatches through that documented local HTTP API instead:

- ``POST /api/session`` creates an independent child session of the active host
  session and returns the provider-issued session id.
- ``POST /api/session/<id>/prompt`` queues the Engineer prompt and starts the agent.
- ``POST /api/experimental/session/<id>/wait`` blocks until the agent is idle.
- ``GET  /api/experimental/session/<id>/export`` returns the provider-owned
  transcript, terminal outcome and assistant output for that exact session.

Auth is the local service password from ``~/.config/opencode/service.json``
(Basic ``opencode:<password>``). The service URL comes from
``OPENCODE_SERVICE_URL`` or the documented ``opencode service status`` command.

No mock sessions, UI scraping or locally invented role output is used. If the
service is unavailable, ``create_adapter`` falls back to the CLI adapter.
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

try:  # imported as runtime.adapters.service_api_adapter
    from .opencode_adapter import (
        ALLOWED_OUTPUT_STATUSES,
        MAX_OUTPUT_CHARS,
        OPTIONAL_OUTPUT_FIELDS,
        REQUIRED_OUTPUT_FIELDS,
        TERMINAL_OUTCOMES,
        AdapterError,
        _normalise_bool,
        build_engineer_task_prompt,
        build_readiness_prompt,
        extract_json_object,
    )
except ImportError:  # pragma: no cover - script import
    from opencode_adapter import (  # type: ignore
        ALLOWED_OUTPUT_STATUSES,
        MAX_OUTPUT_CHARS,
        OPTIONAL_OUTPUT_FIELDS,
        REQUIRED_OUTPUT_FIELDS,
        TERMINAL_OUTCOMES,
        AdapterError,
        _normalise_bool,
        build_engineer_task_prompt,
        build_readiness_prompt,
        extract_json_object,
    )

SERVICE_PASSWORD_ENV = "OPENCODE_SERVICE_PASSWORD"
SERVICE_URL_ENV = "OPENCODE_SERVICE_URL"
PARENT_SESSION_ENV = "OPENCODE_SESSION_ID"
DEFAULT_MODEL = "opencode/big-pickle"
FALLBACK_MODELS_ENV = "ENGINEER_FALLBACK_MODELS"
# Free already-connected candidates tried only after a real provider rate-limit
# event on another model; paid models are never silently selected.
BUILTIN_FALLBACK_MODELS = ("opencode/nemotron-3.5-lightning-free",)


def _is_provider_rate_limit(exported: dict[str, Any] | None) -> bool:
    """True when the failed provider session reports a real rate-limit error."""
    if not exported:
        return False
    for message in exported.get("messages") or []:
        error = message.get("error")
        if not isinstance(error, dict):
            continue
        kind = str(error.get("type") or "").casefold()
        status = str(error.get("status") or "")
        message_text = str(error.get("message") or "").casefold()
        if status == "429" or "free-limit" in kind or "rate-limit" in kind:
            return True
        if "limit" in kind or "usage limit reached" in message_text:
            return True
    return False


def _discover_fallback_models() -> list[str]:
    """List free already-connected models exposed by the provider itself."""
    executable = shutil_which("opencode")
    if not executable:
        return []
    try:
        proc = subprocess.run(
            [executable, "models"], capture_output=True, text=True, timeout=45,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    output = (proc.stdout or "") + (proc.stderr or "")
    discovered = sorted(set(re.findall(r"\bopencode/[A-Za-z0-9_.-]+\b", output)))
    return [model for model in discovered if model.endswith("-free") and "vl-free" not in model]


def _service_config_path() -> Path:
    override = os.environ.get("OPENCODE_CONFIG_DIR", "").strip()
    base = Path(override) if override else Path.home() / ".config" / "opencode"
    return base / "service.json"


def read_service_password() -> str:
    """Return the local service password without ever logging it."""
    password = os.environ.get(SERVICE_PASSWORD_ENV, "").strip()
    if password:
        return password
    path = _service_config_path()
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return ""
    value = config.get("password")
    return str(value).strip() if value else ""


def discover_service_url() -> str:
    """Resolve the background service base URL from env or the CLI status output."""
    explicit = os.environ.get(SERVICE_URL_ENV, "").strip()
    if explicit:
        return explicit.rstrip("/")
    executable = shutil_which("opencode")
    if not executable:
        return ""
    try:
        proc = subprocess.run(
            [executable, "service", "status"],
            capture_output=True, text=True, timeout=45,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    match = re.search(r"https?://[^\s]+", (proc.stdout or "") + (proc.stderr or ""))
    return match.group(0).rstrip("/") if match else ""


def shutil_which(name: str) -> str | None:
    import shutil

    return shutil.which(name)


class ServiceApiAdapter:
    """Provider adapter backed by the authorized OpenCode background service."""

    provider_name = "opencode"
    channel = "service_api"

    def __init__(self, context: dict[str, Any] | None = None):
        self.context = context or {}
        self.base_url = discover_service_url()
        self.password = read_service_password()
        self.model = os.environ.get("ENGINEER_AGENT_MODEL", "").strip() or DEFAULT_MODEL
        self._sessions: dict[str, dict[str, Any]] = {}

    # -- transport --------------------------------------------------------
    def _auth_header(self) -> dict[str, str]:
        token = base64.b64encode(f"opencode:{self.password}".encode()).decode()
        return {"Authorization": f"Basic {token}", "Content-Type": "application/json"}

    def _request(
        self,
        method: str,
        path: str,
        body: dict[str, Any] | None = None,
        *,
        timeout: float = 60,
    ) -> dict[str, Any]:
        if not self.base_url:
            raise AdapterError("OpenCode background service URL is unavailable.", retryable=True)
        if not self.password:
            raise AdapterError("OpenCode service password is unavailable.", retryable=True)
        data = json.dumps(body).encode("utf-8") if body is not None else None
        request = urllib.request.Request(
            f"{self.base_url}{path}", data=data, headers=self._auth_header(), method=method,
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                raw = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:800]
            if exc.code == 429 or "limit" in detail.casefold():
                retry_after_seconds = 0.0
                header_value = (exc.headers.get("Retry-After") or "").strip() if exc.headers else ""
                if header_value:
                    try:
                        retry_after_seconds = max(0.0, float(header_value))
                    except ValueError:
                        from email.utils import parsedate_to_datetime
                        try:
                            retry_at = parsedate_to_datetime(header_value)
                            retry_after_seconds = max(0.0, retry_at.timestamp() - time.time())
                        except (ValueError, TypeError, OverflowError):
                            retry_after_seconds = 0.0
                if not retry_after_seconds:
                    try:
                        payload = json.loads(detail)
                    except json.JSONDecodeError:
                        payload = {}
                    nested = payload.get("error") if isinstance(payload.get("error"), dict) else payload
                    retry_ms = nested.get("retryAfterMs") or nested.get("retry_after_ms") or 0
                    try:
                        retry_after_seconds = max(0.0, float(retry_ms) / 1000.0)
                    except (TypeError, ValueError):
                        retry_after_seconds = 0.0
                    retry_after_seconds = retry_after_seconds or max(
                        0.0, float(nested.get("retry_after_seconds") or nested.get("retryAfterSeconds") or 0)
                    )
                raise AdapterError(
                    f"Provider rate limit: {detail}", retryable=True,
                    retry_after_seconds=retry_after_seconds,
                ) from exc
            raise AdapterError(f"Service request {method} {path} failed ({exc.code}): {detail}") from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise AdapterError(f"Service request {method} {path} failed: {exc}", retryable=True) from exc
        if not raw.strip():
            return {}
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise AdapterError(f"Service returned non-JSON for {path}: {raw[:300]}") from exc
        return payload if isinstance(payload, dict) else {"data": payload}

    # -- quota persistence ------------------------------------------------
    def _quota_state_path(self) -> Path:
        root = Path(self.context.get("engineers_root") or ".")
        return root / ".runtime" / "quota_state.json"

    def _write_quota(self, state: dict[str, Any]) -> None:
        path = self._quota_state_path()
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        except OSError:
            return

    def _record_quota_state(self, exported: dict[str, Any] | None, session_id: str) -> None:
        """Persist a provider rate limit observed in the session transcript."""
        if not exported:
            return
        # A later terminal success in the same transcript proves the failed
        # transient is not the current provider state.
        if self._outcome(exported) == "succeeded":
            return
        for message in exported.get("messages") or []:
            error = message.get("error")
            if not isinstance(error, dict):
                continue
            is_limit = str(error.get("status")) == "429" or "limit" in str(error.get("type", "")).casefold()
            if not is_limit:
                continue
            try:
                retry_ms = int(error.get("retryAfterMs") or 0)
            except (TypeError, ValueError):
                retry_ms = 0
            now_ms = int(time.time() * 1000)
            self._write_quota({
                "schema_version": 1,
                "channel": self.channel,
                "blocked": True,
                "error_type": error.get("type"),
                "status": error.get("status"),
                "message": error.get("message"),
                "retry_after_ms": retry_ms,
                "observed_at_epoch_ms": now_ms,
                "retry_at_epoch_ms": now_ms + retry_ms,
                "session_id": session_id,
                "model": (getattr(self, "_sessions", {}).get(session_id) or {}).get("model") or self.model,
            })
            return

    def _record_channel_healthy(self, session_id: str, *, model: str | None = None) -> None:
        """Record real provider access after a successfully accepted dispatch."""
        self._write_quota({
            "schema_version": 1,
            "channel": self.channel,
            "blocked": False,
            "verified_at_epoch_ms": int(time.time() * 1000),
            "session_id": session_id,
            "model": model or self.model,
        })

    def _fallback_models(self, tried: set[str] | list[str]) -> list[str]:
        """Return unused free compatible models, preferring verified candidates."""
        attempted = {str(model) for model in tried if model}
        explicit = os.environ.get(FALLBACK_MODELS_ENV, "").strip()
        if explicit:
            candidates = [item.strip() for item in explicit.split(",") if item.strip()]
        else:
            candidates = list(BUILTIN_FALLBACK_MODELS) + _discover_fallback_models()
        # Prefer the verified free text model, then any other provider-listed
        # free model; never silently choose a paid or vision-only variant.
        ordered: list[str] = []
        for preferred in BUILTIN_FALLBACK_MODELS + tuple(candidates):
            if preferred in ordered:
                continue
            if explicit or (
                preferred in BUILTIN_FALLBACK_MODELS
                or (preferred.startswith("opencode/") and preferred.endswith("-free") and "vl-free" not in preferred)
            ):
                ordered.append(preferred)
        return [model for model in ordered if model not in attempted]

    def _retry_alternate_model(self, session_id: str) -> str | None:
        """Create one retry session on an unused already-connected compatible model."""
        saved = self._sessions.get(session_id) or {}
        prompt_text = str(saved.get("prompt_text") or "")
        title = str(saved.get("title") or "Engineer task")
        engineer = str(saved.get("engineer") or title)
        if not prompt_text:
            return None
        tried = list(saved.get("tried_models") or [saved.get("model") or self.model])
        candidates = self._fallback_models(tried)
        if not candidates:
            return None
        parent = str(saved.get("parent") or "") or self._parent_session()
        if not parent:
            return None
        model = candidates[0]
        body: dict[str, Any] = {"title": title + " (provider model fallback)", "parentID": parent}
        provider_id, _, model_id = model.partition("/")
        if provider_id and model_id:
            body["model"] = {"providerID": provider_id, "id": model_id}
        created = self._request("POST", "/api/session", body, timeout=60)
        info = created.get("data") or {}
        retry_id = str(info.get("id") or "")
        if not retry_id:
            return None
        try:
            self._request(
                "POST", f"/api/session/{retry_id}/prompt", {"text": prompt_text}, timeout=90,
            )
        except AdapterError:
            raise
        # Permit creation of this retry session despite a model-specific block;
        # provider terminal output for `model` still decides whether it passes.
        self._write_quota({
            "schema_version": 1,
            "channel": self.channel,
            "blocked": False,
            "session_id": retry_id,
            "model": model,
            "fallback_from_session": session_id,
            "fallback_reason": "provider.free-limit",
        })
        self._sessions[retry_id] = {
            **saved,
            "model": model,
            "tried_models": tried + [model],
            "parent": parent,
            "title": title,
            "prompt_text": prompt_text,
            "engineer": engineer,
            "fallback_from": session_id,
        }
        return retry_id

    def quota_blocked(self, now_ms: int | None = None) -> dict[str, Any]:
        path = self._quota_state_path()
        if not path.is_file():
            return {"blocked": False}
        try:
            state = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {"blocked": False}
        if str(state.get("channel") or "cli") != self.channel:
            return {"blocked": False, "stale_channel": state.get("channel") or "cli"}
        retry_at = int(state.get("retry_at_epoch_ms") or 0)
        now = int(time.time() * 1000) if now_ms is None else int(now_ms)
        return {
            **state,
            "blocked": bool(state.get("blocked")) and now < retry_at,
            "retry_at_epoch_ms": retry_at,
            "remaining_seconds": max(0, (retry_at - now) // 1000),
        }

    # -- provider helpers -------------------------------------------------
    def _parent_session(self, exported: dict[str, Any] | None = None) -> str:
        explicit = (
            os.environ.get(PARENT_SESSION_ENV, "").strip()
            or str(self.context.get("parent_session_id") or "").strip()
        )
        if explicit:
            return explicit
        active = self._request("GET", "/api/session/active", timeout=30).get("data") or {}
        for session_id, value in active.items():
            if isinstance(value, dict) and value.get("type") == "running":
                return str(session_id)
        return ""

    def _export(self, session_id: str) -> dict[str, Any]:
        payload = self._request(
            "GET", f"/api/experimental/session/{session_id}/export", timeout=60,
        )
        data = payload.get("data")
        return data if isinstance(data, dict) else {}

    def _outcome(self, exported: dict[str, Any]) -> str:
        info = exported.get("info") or {}
        outcome = str(info.get("outcome") or "").strip().casefold()
        if outcome:
            return outcome
        for message in reversed(exported.get("messages") or []):
            if message.get("type") == "idle":
                return str(message.get("outcome") or "").strip().casefold()
        return ""

    # -- contract ---------------------------------------------------------
    def probe(self) -> dict[str, Any]:
        capabilities = {
            "connected": False,
            "supports_independent_sessions": False,
            "supports_dispatch": False,
            "supports_wait": False,
            "supports_output_retrieval": False,
        }
        try:
            self._request("GET", "/openapi.json", timeout=45)
            parent = self._parent_session()
        except AdapterError as exc:
            return {
                **capabilities,
                "provider": self.provider_name,
                "version": "opencode-service",
                "reason": str(exc)[:500],
            }
        return {
            **{key: True for key in capabilities},
            "provider": self.provider_name,
            "channel": self.channel,
            "service_url": self.base_url,
            "parent_session_id": parent,
            "version": "opencode-service",
            "reason": None if parent else "No running host session to parent Engineer sessions.",
        }

    def dispatch(self, task: dict[str, Any], *, engineer: str) -> dict[str, Any]:
        blocked = self.quota_blocked()
        if blocked.get("blocked"):
            raise AdapterError(
                "Provider rate limit is still active; retry after the persisted window.",
                retryable=True,
                retry_after_seconds=float(blocked.get("remaining_seconds") or 0),
            )
        parent = self._parent_session()
        if not parent:
            raise AdapterError("No running host session found for child dispatch.", retryable=True)
        readiness = str(task.get("kind") or "") == "framework_readiness_check"
        prompt_text = (
            build_readiness_prompt(task) if readiness else build_engineer_task_prompt(task)
        )
        prompt_text = (
            prompt_text
            + "\n\nReturn only the single JSON object described above; no prose, no code fence.\n"
        )
        title = f"Engineer readiness: {engineer}" if readiness else f"Engineer task: {engineer}"
        body: dict[str, Any] = {"title": title, "parentID": parent}
        model = self.model
        if model:
            provider_id, _, model_id = model.partition("/")
            if provider_id and model_id:
                body["model"] = {"providerID": provider_id, "id": model_id}
        created = self._request("POST", "/api/session", body, timeout=60)
        info = created.get("data") or {}
        session_id = str(info.get("id") or "")
        if not session_id:
            raise AdapterError("Service did not return a session id for the Engineer task.", retryable=True)
        try:
            self._request(
                "POST",
                f"/api/session/{session_id}/prompt",
                {"text": prompt_text},
                timeout=90,
            )
        except AdapterError as exc:
            self._record_quota_state(
                {"messages": [{"error": {"type": "provider.free-limit", "status": 429,
                                        "message": str(exc),
                                        "retryAfterMs": int(getattr(exc, "retry_after_seconds", 0) * 1000)}}]},
                session_id,
            ) if exc.retryable else None
            raise
        self._sessions[session_id] = {
            "engineer": engineer,
            "parent": parent,
            "title": title,
            "prompt_text": prompt_text,
            "model": model,
            "tried_models": [model] if model else [],
        }
        return {
            "session_id": session_id,
            "engineer": engineer,
            "provider": self.provider_name,
            "channel": self.channel,
            "simulated": False,
            "dry_run": False,
        }

    def wait(self, session_id: str, *, timeout_seconds: int = 300) -> dict[str, Any]:
        deadline = time.time() + max(5, int(timeout_seconds))
        while time.time() < deadline:
            remaining = max(5.0, deadline - time.time())
            try:
                self._request(
                    "POST", f"/api/experimental/session/{session_id}/wait", {},
                    timeout=min(remaining, 120),
                )
            except AdapterError as exc:
                if not exc.retryable:
                    raise
            exported = self._export(session_id)
            outcome = self._outcome(exported)
            if outcome in TERMINAL_OUTCOMES:
                self._record_quota_state(exported, session_id)
                if outcome == "succeeded":
                    self._record_channel_healthy(
                        session_id,
                        model=str((self._sessions.get(session_id) or {}).get("model") or self.model),
                    )
                elif _is_provider_rate_limit(exported):
                    retry_id = self._retry_alternate_model(session_id)
                    if retry_id:
                        remaining = max(5, int(deadline - time.time()))
                        return self.wait(retry_id, timeout_seconds=remaining)
                return {
                    "completed": outcome == "succeeded",
                    "session_id": session_id,
                    "outcome": outcome,
                    "reason": None if outcome == "succeeded" else f"Provider session outcome: {outcome}",
                }
            if time.time() < deadline:
                time.sleep(1.5)
        return {
            "completed": False,
            "session_id": session_id,
            "outcome": "timeout",
            "reason": f"Provider session did not reach a terminal state within {timeout_seconds}s",
        }

    def get_output(self, session_id: str) -> dict[str, Any]:
        entry = self._sessions.get(session_id) or {}
        expected_engineer = str(entry.get("engineer") or "")
        exported = self._export(session_id)
        if not exported:
            raise AdapterError(f"Provider export unavailable for session {session_id}")
        if str((exported.get("info") or {}).get("id") or "") != session_id:
            raise AdapterError("Provider export does not match the dispatched session id")
        texts: list[str] = []
        for message in exported.get("messages") or []:
            if message.get("type") != "assistant":
                continue
            for part in message.get("content") or []:
                if part.get("type") == "text" and part.get("text"):
                    texts.append(str(part["text"]))
        raw = "\n".join(texts).strip()[:MAX_OUTPUT_CHARS]
        parsed = extract_json_object(raw)
        if parsed is None:
            return {
                "engineer_name": expected_engineer or None,
                "status": "FAIL",
                "evidence": (raw[:500] or "No assistant output was returned."),
                "session_id": session_id,
                "raw_output_present": bool(raw),
            }
        output = {field: parsed.get(field) for field in REQUIRED_OUTPUT_FIELDS}
        for field in OPTIONAL_OUTPUT_FIELDS:
            if field in parsed:
                output[field] = parsed[field]
        for field in ("charter_read", "profile_read", "domain_understood"):
            output[field] = _normalise_bool(output.get(field))
        status = str(output.get("status") or "").strip().upper()
        output["status"] = status if status in ALLOWED_OUTPUT_STATUSES else "FAIL"
        findings = output.get("findings")
        if findings is not None and not (
            isinstance(findings, list) and all(isinstance(item, dict) for item in findings)
        ):
            output["findings"] = []
        output["engineer_name"] = str(output.get("engineer_name") or "")
        if expected_engineer and output["engineer_name"] != expected_engineer:
            output["status"] = "FAIL"
            output["evidence"] = (
                f"Engineer identity mismatch: expected {expected_engineer}, got "
                f"{output['engineer_name'] or 'missing'}. {str(output.get('evidence') or '')[:300]}"
            ).strip()
        output["session_id"] = session_id
        output["raw_output_present"] = bool(raw)
        return output


def create_adapter(context: dict[str, Any] | None = None) -> Any:
    """Return the service adapter when the authorized service is reachable."""
    context = context or {}
    adapter = ServiceApiAdapter(context)
    probe = adapter.probe()
    if probe.get("connected") and probe.get("supports_dispatch"):
        return adapter
    try:
        from .opencode_adapter import create_adapter as create_cli_adapter
    except ImportError:  # pragma: no cover
        from opencode_adapter import create_adapter as create_cli_adapter  # type: ignore
    return create_cli_adapter(context)
