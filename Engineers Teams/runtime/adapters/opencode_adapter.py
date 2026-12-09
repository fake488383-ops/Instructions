"""OpenCode host adapter for the Connection Bridge.

Uses only documented OpenCode v2 CLI interfaces:

- ``opencode run --format json`` creates one independent session per dispatch
  and streams JSONL events that carry the provider-issued session ID.
- ``opencode session export <session-id>`` returns the provider's own record of
  that exact session, including its terminal outcome and assistant output.

No private UI scraping, mock sessions or locally generated role labels are used.
The optional ``ENGINEER_AGENT_MODEL`` environment variable selects a model for
dispatched sessions; otherwise the host's configured default model is used.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any

REQUIRED_OUTPUT_FIELDS = (
    "engineer_name",
    "charter_read",
    "profile_read",
    "domain_understood",
    "status",
    "evidence",
)
OPTIONAL_OUTPUT_FIELDS = ("summary", "findings", "files_inspected")
TERMINAL_OUTCOMES = {"succeeded", "failed", "cancelled", "error"}
ALLOWED_OUTPUT_STATUSES = {"PASS", "FAIL", "BLOCKED"}
MAX_SESSION_SCAN_BYTES = 2_000_000
MAX_OUTPUT_CHARS = 200_000
MAX_EXPORT_BYTES = 16_000_000
SESSION_RETENTION_DAYS = 7


class AdapterError(RuntimeError):
    """Provider failure with bounded-retry metadata understood by the bridge."""

    def __init__(self, message: str, *, retryable: bool = False, retry_after_seconds: float = 0):
        super().__init__(message)
        self.retryable = retryable
        self.retry_after_seconds = retry_after_seconds


def _json_objects(text: str) -> list[dict[str, Any]]:
    """Return every balanced top-level JSON object found in free-form text."""
    found: list[dict[str, Any]] = []
    for match in re.finditer(r"\{", text):
        start = match.start()
        depth = 0
        in_string = False
        escaped = False
        for index in range(start, len(text)):
            char = text[index]
            if in_string:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    in_string = False
                continue
            if char == '"':
                in_string = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    try:
                        value = json.loads(text[start:index + 1])
                    except json.JSONDecodeError:
                        pass
                    else:
                        if isinstance(value, dict):
                            found.append(value)
                    break
    return found


def extract_json_object(text: str) -> dict[str, Any] | None:
    """Pick the last structured object that looks like the readiness result."""
    objects = _json_objects(text or "")
    for value in reversed(objects):
        if "engineer_name" in value or "status" in value:
            return value
    return objects[-1] if objects else None


def _normalise_bool(value: Any) -> bool | Any:
    if isinstance(value, bool):
        return value
    if isinstance(value, str) and value.strip().casefold() in ("true", "yes"):
        return True
    if isinstance(value, str) and value.strip().casefold() in ("false", "no"):
        return False
    return value


def build_readiness_prompt(task: dict[str, Any]) -> str:
    """Render the read-only Engineer readiness task as an attached prompt file."""
    engineer = str(task.get("engineer") or "")
    instructions = str(task.get("instructions") or "").strip()
    charter = str(task.get("charter_content") or "")
    profile = str(task.get("profile_content") or "")
    return (
        "# Engineer readiness check (read-only)\n\n"
        f"You are an independent host session performing the readiness check for the "
        f"**{engineer}** role.\n\n"
        "## Task instructions\n\n"
        f"{instructions}\n\n"
        "Do not modify files, run product commands, or claim any work. Do not use tools.\n\n"
        f"## Engineer identity (exact)\n\n{engineer}\n\n"
        "## Complete ENGINEER.md\n\n"
        f"{charter}\n\n"
        "## Complete CAPABILITY_PROFILE.json\n\n"
        f"{profile}\n\n"
        "## Required response\n\n"
        "Return exactly one JSON object and nothing else, with these keys:\n\n"
        "{\n"
        f'  "engineer_name": "{engineer}",\n'
        '  "charter_read": true,\n'
        '  "profile_read": true,\n'
        '  "domain_understood": true,\n'
        '  "status": "PASS",\n'
        '  "evidence": "<one or two concise sentences naming this domain and one concrete responsibility you understood>"\n'
        "}\n\n"
        "Set status to PASS only when charter_read, profile_read and domain_understood are all true. "
        "Never claim PASS if you did not actually read both documents.\n"
    )


def build_engineer_task_prompt(task: dict[str, Any]) -> str:
    """Render a bounded Engineer development/verification task as an attached prompt file."""
    engineer = str(task.get("engineer") or "")
    title = str(task.get("title") or "Engineer task").strip()
    instructions = str(task.get("instructions") or task.get("description") or "").strip()
    criteria = task.get("acceptance_criteria") or []
    context = str(task.get("context") or "").strip()
    charter = str(task.get("charter_content") or "")
    profile = str(task.get("profile_content") or "")
    criteria_text = "\n".join(f"- {item}" for item in criteria) if criteria else "- Complete the bounded task with evidence."
    sections = [
        f"# Engineer task: {title}\n",
        f"You are the independent **{engineer}** session. Work only inside this role's domain.\n",
        "## Task instructions\n",
        instructions or "Inspect the supplied context and return an evidence-backed domain assessment.",
        "\n## Acceptance criteria\n",
        criteria_text,
        "\n## Supplied project context\n",
        context or "No additional context was supplied; rely on the charter and profile.",
    ]
    if charter:
        sections += ["\n## Complete ENGINEER.md\n", charter]
    if profile:
        sections += ["\n## Complete CAPABILITY_PROFILE.json\n", profile]
    sections += [
        "\n## Rules\n",
        "- Do not modify files, run product commands, or spawn other agents in this session.\n"
        "- Stay inside your own domain; hand off cross-domain findings instead of taking them over.\n"
        "- Never claim a check, build, test or runtime result that you did not actually verify from the supplied evidence.\n",
        "\n## Required response\n",
        "Return exactly one JSON object and nothing else:\n",
        "{\n",
        f'  "engineer_name": "{engineer}",\n',
        '  "domain_understood": true,\n',
        '  "status": "PASS",\n',
        '  "summary": "<one or two sentences: what you assessed and the outcome>",\n',
        '  "evidence": "<concrete evidence from the supplied context that supports the status>",\n',
        '  "findings": [\n    {"severity": "LOW", "title": "<short finding title>", "detail": "<short detail>"}\n  ]\n',
        "}\n\n",
        "Use status PASS only when your domain assessment found no unresolved problem. "
        "Use FAIL for a confirmed domain defect and BLOCKED when required evidence is missing. "
        "Return an empty findings list when there is nothing to report.\n",
    ]
    return "\n".join(sections)


class OpenCodeAdapter:
    """Provider adapter backed by the documented OpenCode CLI session interface."""

    provider_name = "opencode"

    def __init__(self, context: dict[str, Any] | None = None):
        self.context = context or {}
        self.executable = shutil.which("opencode")
        self.model = os.environ.get("ENGINEER_AGENT_MODEL", "").strip() or None
        self.work_root = Path(tempfile.gettempdir()) / "agentix-opencode-adapter"
        self.work_root.mkdir(parents=True, exist_ok=True)
        self._sessions: dict[str, dict[str, Any]] = {}
        self._prune_work_root()

    def _prune_work_root(self) -> None:
        """Delete adapter session artifacts older than the retention window."""
        cutoff = time.time() - SESSION_RETENTION_DAYS * 86400
        try:
            entries = list(self.work_root.iterdir())
        except OSError:
            return
        for path in entries:
            try:
                if path.is_dir() and path.stat().st_mtime < cutoff:
                    shutil.rmtree(path, ignore_errors=True)
            except OSError:
                continue

    def _cleanup(self, session_id: str, *, terminate: bool = True) -> None:
        """Close handles and stop the process once a session no longer needs them."""
        entry = self._sessions.get(session_id)
        if not entry:
            return
        process = entry.get("process")
        if terminate and process is not None and process.poll() is None:
            try:
                process.terminate()
            except OSError:
                pass
        for handle_key in ("stdout_handle", "stderr_handle"):
            handle = entry.get(handle_key)
            if handle is not None and not handle.closed:
                try:
                    handle.close()
                except OSError:
                    pass
        # The attached prompt can contain host config or project context; drop it
        # as soon as the session no longer needs it instead of retaining it.
        prompt_path = entry.get("prompt_path")
        if isinstance(prompt_path, Path) and prompt_path.is_file():
            try:
                prompt_path.unlink()
            except OSError:
                pass

    def _quota_state_path(self) -> Path:
        root = Path(self.context.get("engineers_root") or ".")
        return root / ".runtime" / "quota_state.json"

    def _record_quota_state(self, exported: dict[str, Any] | None, session_id: str) -> None:
        """Persist a provider rate limit so later runs can respect Retry-After."""
        if not exported:
            return
        for message in exported.get("messages") or []:
            error = message.get("error")
            if not isinstance(error, dict):
                continue
            is_limit = str(error.get("status")) == "429" or "limit" in str(error.get("type", "")).casefold()
            if not is_limit:
                continue
            retry_ms = error.get("retryAfterMs")
            try:
                retry_ms = int(retry_ms) if retry_ms is not None else 0
            except (TypeError, ValueError):
                retry_ms = 0
            now_ms = int(time.time() * 1000)
            state = {
                "schema_version": 1,
                "channel": "cli",
                "blocked": True,
                "error_type": error.get("type"),
                "status": error.get("status"),
                "message": error.get("message"),
                "retry_after_ms": retry_ms,
                "observed_at_epoch_ms": now_ms,
                "retry_at_epoch_ms": now_ms + retry_ms,
                "session_id": session_id,
            }
            path = self._quota_state_path()
            try:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
            except OSError:
                return
            return

    def quota_blocked(self, now_ms: int | None = None) -> dict[str, Any]:
        """Report whether the persisted provider rate limit still blocks dispatch."""
        path = self._quota_state_path()
        if not path.is_file():
            return {"blocked": False}
        try:
            state = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {"blocked": False}
        if state.get("channel") and state.get("channel") != "cli":
            return {"blocked": False, "stale_channel": state.get("channel")}
        retry_at = int(state.get("retry_at_epoch_ms") or 0)
        now = int(time.time() * 1000) if now_ms is None else int(now_ms)
        return {
            **state,
            "blocked": bool(state.get("blocked")) and now < retry_at,
            "retry_at_epoch_ms": retry_at,
            "remaining_seconds": max(0, (retry_at - now) // 1000),
        }

    # -- provider helpers -------------------------------------------------
    def _capture(self, args: list[str], *, timeout: float = 60) -> dict[str, Any]:
        if not self.executable:
            return {"returncode": -1, "stdout": "", "stderr": "opencode CLI not found on PATH"}
        with tempfile.TemporaryDirectory(dir=str(self.work_root)) as tmp:
            stdout_path = Path(tmp) / "capture.stdout"
            stderr_path = Path(tmp) / "capture.stderr"
            try:
                with open(stdout_path, "wb") as out_handle, open(stderr_path, "wb") as err_handle:
                    proc = subprocess.run(
                        [self.executable, *args],
                        cwd=str(self.work_root),
                        stdout=out_handle,
                        stderr=err_handle,
                        timeout=timeout,
                    )
            except (OSError, subprocess.TimeoutExpired) as exc:
                return {"returncode": -1, "stdout": "", "stderr": f"{type(exc).__name__}: {exc}"}
            captured: dict[str, Any] = {"returncode": proc.returncode}
            for key, path in (("stdout", stdout_path), ("stderr", stderr_path)):
                try:
                    size = path.stat().st_size
                except OSError:
                    size = 0
                if size > MAX_EXPORT_BYTES:
                    captured[key] = ""
                    captured["bounded_error"] = (
                        f"{key} exceeded the {MAX_EXPORT_BYTES} byte capture bound"
                    )
                    captured["returncode"] = -2
                    continue
                captured[key] = path.read_text(encoding="utf-8", errors="replace")
            return captured

    def _export(self, session_id: str) -> dict[str, Any] | None:
        result = self._capture(["session", "export", session_id], timeout=60)
        if result["returncode"] != 0:
            return None
        try:
            data = json.loads(result["stdout"])
        except json.JSONDecodeError:
            return None
        return data if isinstance(data, dict) else None

    @staticmethod
    def _outcome(exported: dict[str, Any] | None) -> str:
        if not exported:
            return ""
        info = exported.get("info") or {}
        return str(info.get("outcome") or "").strip().casefold()

    # -- Connection Bridge contract ---------------------------------------
    def probe(self) -> dict[str, Any]:
        capabilities = {
            "connected": False,
            "supports_independent_sessions": False,
            "supports_dispatch": False,
            "supports_wait": False,
            "supports_output_retrieval": False,
        }
        if not self.executable:
            return {**capabilities, "provider": self.provider_name, "reason": "opencode CLI not found on PATH"}
        version = self._capture(["--version"], timeout=30)
        models = self._capture(["models"], timeout=90)
        connected = version["returncode"] == 0 and models["returncode"] == 0
        reason = None
        if not connected:
            reason = (version["stderr"] or models["stderr"] or "OpenCode CLI did not respond").strip()[:500]
        return {
            **{key: connected for key in capabilities},
            "provider": self.provider_name,
            "version": version["stdout"].strip(),
            "reason": reason,
        }

    def dispatch(self, task: dict[str, Any], *, engineer: str) -> dict[str, Any]:
        if not self.executable:
            raise AdapterError("opencode CLI not found on PATH")
        session_dir = self.work_root / f"{time.strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:8]}"
        session_dir.mkdir(parents=True, exist_ok=True)
        prompt_path = session_dir / "readiness_prompt.md"
        prompt_text = (
            build_readiness_prompt(task)
            if str(task.get("kind") or "") == "framework_readiness_check"
            else build_engineer_task_prompt(task)
        )
        prompt_path.write_text(prompt_text, encoding="utf-8")
        stdout_path = session_dir / "run.jsonl"
        stderr_path = session_dir / "run.stderr.log"
        readiness = str(task.get("kind") or "") == "framework_readiness_check"
        title = f"Engineer readiness: {engineer}" if readiness else f"Engineer task: {engineer}"
        message = (
            "Read the attached readiness prompt and follow it exactly. Reply with only the JSON object it requests."
            if readiness
            else "Read the attached Engineer task and follow it exactly. Reply with only the JSON object it requests."
        )
        args = [
            self.executable,
            "run",
            "--format",
            "json",
            "--title",
            title,
        ]
        if self.model:
            args += ["--model", self.model]
        args += [
            "--file",
            str(prompt_path),
            message,
        ]
        stdout_handle = open(stdout_path, "w", encoding="utf-8", errors="replace")
        stderr_handle = open(stderr_path, "w", encoding="utf-8", errors="replace")
        try:
            process = subprocess.Popen(
                args,
                cwd=str(session_dir),
                stdout=stdout_handle,
                stderr=stderr_handle,
            )
        except OSError as exc:
            stdout_handle.close()
            stderr_handle.close()
            try:
                prompt_path.unlink()
            except OSError:
                pass
            raise AdapterError(f"Could not start OpenCode session: {exc}", retryable=True) from exc

        try:
            session_id = ""
            deadline = time.time() + 90
            while time.time() < deadline and not session_id:
                if stdout_path.exists():
                    with open(stdout_path, "r", encoding="utf-8", errors="replace") as stream:
                        chunk = stream.read(MAX_SESSION_SCAN_BYTES)
                    for line in chunk.splitlines():
                        try:
                            event = json.loads(line)
                        except json.JSONDecodeError:
                            continue
                        candidate = event.get("sessionID") or event.get("session_id")
                        if candidate:
                            session_id = str(candidate)
                            break
                if not session_id:
                    if process.poll() is not None:
                        break
                    time.sleep(0.5)
        except BaseException:
            # Any failure while tracking the provider session must not leak the
            # child process, its log handles or the attached prompt file.
            if process.poll() is None:
                try:
                    process.kill()
                except OSError:
                    pass
            stdout_handle.close()
            stderr_handle.close()
            try:
                prompt_path.unlink()
            except OSError:
                pass
            raise
        if not session_id:
            if process.poll() is None:
                try:
                    process.kill()
                except OSError:
                    pass
            stdout_handle.close()
            stderr_handle.close()
            try:
                prompt_path.unlink()
            except OSError:
                pass
            tail = ""
            if stderr_path.exists():
                tail = stderr_path.read_text(encoding="utf-8", errors="replace")[-800:]
            raise AdapterError(f"OpenCode did not return a provider session id. {tail}".strip(), retryable=True)

        self._sessions[session_id] = {
            "process": process,
            "directory": session_dir,
            "prompt_path": prompt_path,
            "stdout_path": stdout_path,
            "stderr_path": stderr_path,
            "stdout_handle": stdout_handle,
            "stderr_handle": stderr_handle,
            "engineer": engineer,
        }
        return {
            "session_id": session_id,
            "engineer": engineer,
            "provider": self.provider_name,
            "simulated": False,
            "dry_run": False,
            "evidence_path": str(session_dir),
        }

    def wait(self, session_id: str, *, timeout_seconds: int = 90) -> dict[str, Any]:
        deadline = time.time() + max(5, int(timeout_seconds))
        entry = self._sessions.get(session_id) or {}
        while time.time() < deadline:
            exported = self._export(session_id)
            outcome = self._outcome(exported)
            if outcome in TERMINAL_OUTCOMES:
                self._record_quota_state(exported, session_id)
                # Always release handles once the provider state is terminal; a
                # caller may legitimately stop after wait() without get_output().
                self._cleanup(session_id, terminate=outcome != "succeeded")
                return {
                    "completed": outcome == "succeeded",
                    "session_id": session_id,
                    "outcome": outcome,
                    "reason": None if outcome == "succeeded" else f"Provider session outcome: {outcome}",
                }
            process = entry.get("process")
            if process is not None and process.poll() is not None and not exported:
                self._cleanup(session_id)
                return {
                    "completed": False,
                    "session_id": session_id,
                    "outcome": "process_exited_without_provider_state",
                    "reason": (
                        f"OpenCode exited with code {process.returncode} before the provider "
                        "recorded a terminal session state."
                    ),
                }
            time.sleep(1.5)
        self._cleanup(session_id)
        return {
            "completed": False,
            "session_id": session_id,
            "outcome": "timeout",
            "reason": f"Provider session did not reach a terminal state within {timeout_seconds}s",
        }

    def get_output(self, session_id: str) -> dict[str, Any]:
        entry = self._sessions.get(session_id) or {}
        expected_engineer = str(entry.get("engineer") or "")
        try:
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
        finally:
            self._cleanup(session_id)


def create_adapter(context: dict[str, Any] | None = None) -> OpenCodeAdapter:
    return OpenCodeAdapter(context)
