from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


class StateStore:
    """Transactional SQLite store; the Engine owns the single authoritative task state."""

    def __init__(self, path: str | Path):
        self.path = Path(path).expanduser().resolve()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.db() as connection:
            connection.execute(
                "CREATE TABLE IF NOT EXISTS tasks("
                "id TEXT PRIMARY KEY,payload TEXT NOT NULL,updated TEXT NOT NULL)"
            )
            connection.execute(
                "CREATE TABLE IF NOT EXISTS lessons("
                "id TEXT PRIMARY KEY,payload TEXT NOT NULL,created TEXT NOT NULL)"
            )

    @contextmanager
    def db(self) -> Iterator[sqlite3.Connection]:
        """Yield one connection and always commit/rollback and close its handle."""
        connection = sqlite3.connect(self.path, timeout=15)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def save(self, task: dict) -> None:
        with self.db() as connection:
            connection.execute(
                "INSERT INTO tasks VALUES(?,?,?) "
                "ON CONFLICT(id) DO UPDATE SET "
                "payload=excluded.payload,updated=excluded.updated",
                (
                    task["task_id"],
                    json.dumps(task, ensure_ascii=False),
                    task["updated_at"],
                ),
            )

    def get(self, task_id: str) -> dict | None:
        with self.db() as connection:
            row = connection.execute(
                "SELECT payload FROM tasks WHERE id=?", (task_id,)
            ).fetchone()
        return json.loads(row["payload"]) if row else None

    def add_lesson(self, lesson: dict) -> None:
        with self.db() as connection:
            connection.execute(
                "INSERT OR REPLACE INTO lessons VALUES(?,?,?)",
                (
                    lesson["id"],
                    json.dumps(lesson, ensure_ascii=False),
                    lesson["created_at"],
                ),
            )

    def lessons(self, limit: int = 100) -> list[dict]:
        bounded_limit = max(1, min(limit, 1000))
        with self.db() as connection:
            rows = connection.execute(
                "SELECT payload FROM lessons ORDER BY created DESC LIMIT ?",
                (bounded_limit,),
            ).fetchall()
        return [json.loads(row["payload"]) for row in rows]
