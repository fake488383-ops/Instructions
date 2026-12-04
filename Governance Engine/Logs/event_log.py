"""Append-only JSONL audit events with recursive secret redaction and path confinement."""
from __future__ import annotations
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

LOG_ROOT = Path(__file__).resolve().parent
SENSITIVE = ("token", "password", "secret", "api_key", "private_key", "authorization")
INLINE_SECRET = re.compile(
    r"(?i)\b(api[_-]?key|access[_-]?token|refresh[_-]?token|password|secret)\s*[:=]\s*([^\s,;]+)"
)
BEARER_SECRET = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+")
PRIVATE_KEY = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"
)


def redact(value: Any) -> Any:
    if isinstance(value, dict):
        return {
            key: ("[REDACTED]" if any(item in str(key).lower() for item in SENSITIVE) else redact(item))
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, tuple):
        return [redact(item) for item in value]
    if isinstance(value, str):
        text = INLINE_SECRET.sub(lambda match: f"{match.group(1)}=[REDACTED]", value)
        text = BEARER_SECRET.sub("Bearer [REDACTED]", text)
        return PRIVATE_KEY.sub("[REDACTED PRIVATE KEY]", text)
    return value


def append_event(path: str | Path, event: dict, logs_root: str | Path = LOG_ROOT) -> None:
    if not isinstance(event, dict):
        raise TypeError("event must be an object")
    root = Path(logs_root).expanduser().resolve()
    requested = Path(path).expanduser()
    target = requested if requested.is_absolute() else root / requested
    if target.is_symlink():
        raise PermissionError("Log target cannot be a symbolic link.")
    resolved = target.resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise PermissionError("Log path must remain inside the authorized Logs directory.") from exc
    if resolved.suffix.lower() not in {".log", ".jsonl", ".ndjson", ".out", ".trace"}:
        raise ValueError("Audit log target must use an approved log file extension.")
    resolved.parent.mkdir(parents=True, exist_ok=True)
    record = {**redact(event), "timestamp": datetime.now(timezone.utc).isoformat()}
    with resolved.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, ensure_ascii=False) + "\n")
