"""Append-only JSONL audit events with basic secret redaction."""
import json
from datetime import datetime, timezone
from pathlib import Path
SENSITIVE = ("token", "password", "secret", "api_key", "private_key", "authorization")
def redact(value):
    if isinstance(value, dict):
        return {k: ("[REDACTED]" if any(s in k.lower() for s in SENSITIVE) else redact(v))
                for k, v in value.items()}
    if isinstance(value, list): return [redact(v) for v in value]
    return value
def append_event(path: str | Path, event: dict) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    record = {"timestamp": datetime.now(timezone.utc).isoformat(), **redact(event)}
    with target.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, ensure_ascii=False) + "\n")
