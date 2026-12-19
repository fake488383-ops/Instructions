"""Shared hardening primitives for Intelligent Agent workflow state.

This module validates evidence contracts and provides safe atomic persistence.
It does not dispatch workers, install tools, or make governance decisions.
"""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator

TASK_STATES = {
    "RECEIVED": {"ASSESSING", "BLOCKED"},
    "ASSESSING": {"ASSESSMENT_COMPLETE", "BLOCKED"},
    "ASSESSMENT_COMPLETE": {"PREFLIGHT", "BLOCKED"},
    "PREFLIGHT": {"IMPLEMENTING", "BLOCKED"},
    "IMPLEMENTING": {"SELF_TEST", "BLOCKED"},
    "SELF_TEST": {"QA", "BLOCKED"},
    "QA": {"REPAIR", "COMPLETED", "BLOCKED"},
    "REPAIR": {"SELF_TEST", "QA", "BLOCKED"},
    "COMPLETED": set(),
    "BLOCKED": {"ASSESSING", "PREFLIGHT", "IMPLEMENTING", "QA"},
}


def atomic_write_json(path: str | Path, value: dict[str, Any]) -> None:
    """Write JSON through a unique same-directory temp file and atomic replace."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n",
            prefix=f".{target.name}.", suffix=".tmp",
            dir=target.parent, delete=False,
        ) as handle:
            temporary_name = handle.name
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, target)
    finally:
        if temporary_name and os.path.exists(temporary_name):
            os.unlink(temporary_name)


def validate_preflight_evidence(
    *, status: str, capabilities: dict[str, str],
    permission_scopes: dict[str, str], domain_permissions: dict[str, str],
    host_tools: dict[str, str], expected: dict[str, list[str]] | None = None,
) -> tuple[bool, list[str]]:
    """Reject empty, incomplete, unexpected, or non-AVAILABLE READY evidence."""
    errors: list[str] = []
    groups = {
        "capabilities": capabilities,
        "permission_scopes": permission_scopes,
        "domain_permissions": domain_permissions,
        "host_tools": host_tools,
    }
    if not all(isinstance(value, dict) and value for value in groups.values()):
        errors.append("READY preflight requires non-empty evidence in all four categories.")
    if status.upper() == "READY" and not isinstance(expected, dict):
        errors.append("READY requires an immutable task-derived requirement manifest.")
    if expected is not None:
        if not isinstance(expected, dict):
            errors.append("Requirement manifest must be a structured object.")
        else:
            if set(expected) != set(groups):
                errors.append("Requirement manifest must define exactly the four required categories.")
            for name, values in groups.items():
                required = expected.get(name)
                if (not isinstance(required, list) or not required
                        or not all(isinstance(value, str) and value.strip() for value in required)):
                    errors.append(f"Task requirement manifest is missing a non-empty {name} list.")
                    continue
                if not isinstance(values, dict):
                    errors.append(f"{name} evidence must be a structured object.")
                    continue
                if set(values) != set(required):
                    errors.append(f"{name} keys must exactly match the immutable task requirement manifest.")
    if status.upper() == "READY":
        for name, values in groups.items():
            if not isinstance(values, dict) or any(str(v).upper() != "AVAILABLE" for v in values.values()):
                errors.append(f"READY requires every {name} item to be AVAILABLE.")
    return not errors, errors


def validate_dispatch_attestation(receipt: dict[str, Any], verifier: Any = None) -> tuple[bool, str]:
    """Only a trusted host/provider verifier can authenticate a worker receipt.

    Worker IDs, timestamps, evidence URLs and self-asserted verification flags
    are not attestations. No verifier means BLOCKED by design.
    """
    if not isinstance(receipt, dict):
        return False, "Dispatch receipt is missing or malformed."
    if not callable(verifier):
        return False, "No trusted IDE/provider dispatch-attestation verifier is configured."
    try:
        verified = verifier(receipt)
    except Exception as exc:
        return False, f"Trusted dispatch verifier failed: {type(exc).__name__}."
    if verified is not True:
        return False, "IDE/provider dispatch attestation was not verified."
    return True, "Dispatch receipt authenticated by the trusted host/provider verifier."


def transition_task(current: str, target: str) -> str:
    """Validate a durable task lifecycle transition."""
    source = str(current).upper()
    destination = str(target).upper()
    if source not in TASK_STATES or destination not in TASK_STATES[source]:
        raise ValueError(f"Invalid task transition: {source} -> {destination}.")
    return destination


def validate_package_lock(package: dict[str, Any]) -> list[str]:
    """Require pinned, sourced and integrity-checked package installation inputs."""
    errors = []
    if not isinstance(package, dict):
        return ["Package specification must be an object."]
    name = str(package.get("name", "")).strip()
    version = str(package.get("version", "")).strip()
    digest = str(package.get("sha256", "")).strip().lower()
    index = str(package.get("index_url", "")).strip()
    if not name:
        errors.append("Package name is required.")
    if not version or version in {"*", "latest"}:
        errors.append("A pinned package version is required.")
    if len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
        errors.append("A valid SHA-256 package hash is required.")
    if not index.startswith("https://"):
        errors.append("A trusted HTTPS package index URL is required.")
    return errors


def evidence_digest(payload: dict[str, Any]) -> str:
    """Stable SHA-256 digest for an evidence payload."""
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


class TaskJournal:
    """Append-only, idempotent task checkpoints for restart/recovery workflows."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, *, task_id: str, state: str, summary: str,
               evidence_ref: str, idempotency_key: str) -> dict[str, Any]:
        from datetime import datetime, timezone
        values = (task_id, state, summary, evidence_ref, idempotency_key)
        if any(not isinstance(value, str) or not value.strip() for value in values):
            raise ValueError("Task checkpoint requires task_id, state, summary, evidence_ref and idempotency_key.")
        if state.upper() not in TASK_STATES:
            raise ValueError(f"Unknown task state: {state}.")
        lock_path = self.path.with_name(self.path.name + ".lock")
        with lock_path.open("a+b") as lock_handle:
            if os.name == "nt":
                import msvcrt
                lock_handle.seek(0)
                if lock_handle.read(1) == b"":
                    lock_handle.write(b"0")
                    lock_handle.flush()
                lock_handle.seek(0)
                msvcrt.locking(lock_handle.fileno(), msvcrt.LK_LOCK, 1)
            else:
                import fcntl
                fcntl.flock(lock_handle.fileno(), fcntl.LOCK_EX)
            try:
                events = []
                if self.path.exists():
                    for line in self.path.read_text(encoding="utf-8").splitlines():
                        if line.strip():
                            events.append(json.loads(line))
                existing = next((event for event in events
                                 if event.get("task_id") == task_id and event.get("idempotency_key") == idempotency_key), None)
                if existing:
                    return {"status": "DUPLICATE", "event": existing}
                previous = next((event for event in reversed(events)
                                 if event.get("task_id") == task_id), None)
                if previous:
                    transition_task(previous["state"], state)
                elif state.upper() != "RECEIVED":
                    raise ValueError("The first task checkpoint must use RECEIVED state.")
                event = {
                    "task_id": task_id, "state": state.upper(), "summary": summary.strip(),
                    "evidence_ref": evidence_ref.strip(), "idempotency_key": idempotency_key,
                    "recorded_at": datetime.now(timezone.utc).isoformat(),
                }
                with self.path.open("a", encoding="utf-8", newline="\n") as output:
                    output.write(json.dumps(event, ensure_ascii=False) + "\n")
                    output.flush()
                    os.fsync(output.fileno())
                return {"status": "RECORDED", "event": event}
            finally:
                if os.name == "nt":
                    lock_handle.seek(0)
                    msvcrt.locking(lock_handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(lock_handle.fileno(), fcntl.LOCK_UN)

    def events(self, task_id: str) -> list[dict[str, Any]]:
        lock_path = self.path.with_name(self.path.name + ".lock")
        with lock_path.open("a+b") as lock_handle:
            if os.name == "nt":
                import msvcrt
                lock_handle.seek(0)
                if lock_handle.read(1) == b"":
                    lock_handle.write(b"0")
                    lock_handle.flush()
                lock_handle.seek(0)
                msvcrt.locking(lock_handle.fileno(), msvcrt.LK_LOCK, 1)
            else:
                import fcntl
                fcntl.flock(lock_handle.fileno(), fcntl.LOCK_EX)
            try:
                if not self.path.exists():
                    return []
                return [event for event in (
                    json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines()
                    if line.strip()
                ) if event.get("task_id") == task_id]
            finally:
                if os.name == "nt":
                    lock_handle.seek(0)
                    msvcrt.locking(lock_handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(lock_handle.fileno(), fcntl.LOCK_UN)
