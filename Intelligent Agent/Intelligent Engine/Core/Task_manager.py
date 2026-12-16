"""Small persistent task identity/state primitives."""
from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4
from typing import Any


def create_task(prompt: str) -> dict[str, Any]:
    clean = prompt.strip()
    if not clean:
        raise ValueError("Prompt must not be empty.")
    return {
        "task_id": f"IS-{uuid4().hex[:12].upper()}",
        "prompt": clean,
        "status": "RECEIVED",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
