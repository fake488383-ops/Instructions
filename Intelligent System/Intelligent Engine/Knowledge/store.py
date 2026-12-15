"""Durable, atomic JSON knowledge and task-history store."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from threading import RLock

_LOCK = RLock()


class KnowledgeStore:
    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        if not self.path.exists():
            return []
        data = json.loads(self.path.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("Knowledge store must be a JSON list.")
        return data

    def append(self, record):
        if not isinstance(record, dict):
            raise TypeError("Knowledge records must be dictionaries.")
        with _LOCK:
            rows = self.load()
            rows.append(record)
            self.path.parent.mkdir(parents=True, exist_ok=True)
            fd, temporary = tempfile.mkstemp(prefix="knowledge-", suffix=".tmp", dir=str(self.path.parent))
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as stream:
                    json.dump(rows, stream, indent=2, ensure_ascii=False)
                    stream.write("\n")
                os.replace(temporary, self.path)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
        return len(rows)

    def find(self, *, task_id=None, event_type=None):
        rows = self.load()
        return [row for row in rows
                if (task_id is None or row.get("task_id") == task_id)
                and (event_type is None or row.get("event_type") == event_type)]
