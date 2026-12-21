"""Persistent, domain-scoped memory for the Backend Engineer's evolution workflow.

The SQLite database is stored outside the repository by default. Only validated
lessons are returned for reuse; raw experiences and performance records remain
available for audit and analysis.
"""
import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


def _utc_now():
    return datetime.now(timezone.utc).isoformat()


def _default_database_path():
    override = os.environ.get("INTELLIGENT_EVOLUTION_MEMORY_PATH")
    if override:
        return Path(override).expanduser()
    if os.name == "nt":
        root = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData/Local"))
    else:
        root = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share"))
    return root / "IntelligentSystem" / "BackendEngineer" / "AutonomousEvolution" / "memory.sqlite3"


class MemoryStore:
    """Store and retrieve Backend task experiences, verified lessons and metrics."""

    def __init__(self, database_path=None):
        self.database_path = Path(database_path).expanduser() if database_path else _default_database_path()
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self):
        connection = sqlite3.connect(str(self.database_path), timeout=10)
        connection.row_factory = sqlite3.Row
        return connection

    @contextmanager
    def _session(self):
        db = self._connect()
        try:
            with db:
                yield db
        finally:
            db.close()

    def _initialize(self):
        with self._session() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS experiences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL, outcome TEXT NOT NULL, status TEXT NOT NULL,
                evidence_json TEXT NOT NULL, metadata_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )""")
            db.execute("""CREATE TABLE IF NOT EXISTS lessons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                lesson TEXT NOT NULL, source_experience_id INTEGER,
                evidence_json TEXT NOT NULL, verified INTEGER NOT NULL,
                metadata_json TEXT NOT NULL, created_at TEXT NOT NULL,
                FOREIGN KEY(source_experience_id) REFERENCES experiences(id)
            )""")
            db.execute("""CREATE TABLE IF NOT EXISTS performance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL, metrics_json TEXT NOT NULL,
                measured_at TEXT NOT NULL
            )""")
            db.execute("CREATE INDEX IF NOT EXISTS idx_experiences_created ON experiences(created_at)")
            db.execute("CREATE INDEX IF NOT EXISTS idx_lessons_verified ON lessons(verified, created_at)")
            db.execute("CREATE INDEX IF NOT EXISTS idx_performance_measured ON performance(measured_at)")

    @staticmethod
    def _json(value):
        return json.dumps(value if value is not None else [], ensure_ascii=False, sort_keys=True)

    def record_experience(self, task, outcome, status, evidence=None, metadata=None):
        if not isinstance(task, str) or not task.strip():
            raise ValueError("task must be a non-empty string")
        if not isinstance(outcome, str) or not outcome.strip():
            raise ValueError("outcome must be a non-empty string")
        if not isinstance(status, str) or not status.strip():
            raise ValueError("status must be a non-empty string")
        evidence = evidence or []
        metadata = metadata or {}
        if not isinstance(evidence, list) or not isinstance(metadata, dict):
            raise TypeError("evidence must be a list and metadata must be a dictionary")
        with self._session() as db:
            cursor = db.execute(
                "INSERT INTO experiences(task,outcome,status,evidence_json,metadata_json,created_at) VALUES(?,?,?,?,?,?)",
                (task.strip(), outcome.strip(), status.strip().upper(), self._json(evidence), self._json(metadata), _utc_now())
            )
            return cursor.lastrowid

    def record_lesson(self, lesson, evidence, source_experience_id=None, verified=False, metadata=None):
        if not isinstance(lesson, str) or not lesson.strip():
            raise ValueError("lesson must be a non-empty string")
        if not isinstance(evidence, list) or not evidence or any(not isinstance(item, str) or not item.strip() for item in evidence):
            raise ValueError("a lesson requires non-empty validation evidence references")
        if not isinstance(verified, bool):
            raise TypeError("verified must be a boolean")
        metadata = metadata or {}
        if not isinstance(metadata, dict):
            raise TypeError("metadata must be a dictionary")
        with self._session() as db:
            cursor = db.execute(
                "INSERT INTO lessons(lesson,source_experience_id,evidence_json,verified,metadata_json,created_at) VALUES(?,?,?,?,?,?)",
                (lesson.strip(), source_experience_id, self._json(evidence), int(verified), self._json(metadata), _utc_now())
            )
            return cursor.lastrowid

    def record_performance(self, task, metrics, measured_at=None):
        if not isinstance(task, str) or not task.strip():
            raise ValueError("task must be a non-empty string")
        if not isinstance(metrics, dict) or not metrics:
            raise ValueError("metrics must be a non-empty dictionary")
        with self._session() as db:
            cursor = db.execute(
                "INSERT INTO performance(task,metrics_json,measured_at) VALUES(?,?,?)",
                (task.strip(), self._json(metrics), measured_at or _utc_now())
            )
            return cursor.lastrowid

    def get_context(self, limit=5, include_unverified=False):
        if not isinstance(limit, int) or limit < 1 or limit > 100:
            raise ValueError("limit must be between 1 and 100")
        lesson_filter = "" if include_unverified else "WHERE verified = 1"
        with self._session() as db:
            experiences = db.execute(
                "SELECT * FROM experiences ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
            lessons = db.execute(
                "SELECT * FROM lessons " + lesson_filter + " ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
            performance = db.execute(
                "SELECT * FROM performance ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
        return {
            "experiences": [
                {"id": r["id"], "task": r["task"], "outcome": r["outcome"], "status": r["status"],
                 "evidence": json.loads(r["evidence_json"]), "metadata": json.loads(r["metadata_json"]), "created_at": r["created_at"]}
                for r in experiences
            ],
            "lessons": [
                {"id": r["id"], "lesson": r["lesson"], "source_experience_id": r["source_experience_id"],
                 "evidence": json.loads(r["evidence_json"]), "verified": bool(r["verified"]),
                 "metadata": json.loads(r["metadata_json"]), "created_at": r["created_at"]}
                for r in lessons
            ],
            "performance": [
                {"id": r["id"], "task": r["task"], "metrics": json.loads(r["metrics_json"]), "measured_at": r["measured_at"]}
                for r in performance
            ],
        }

    def counts(self):
        with self._session() as db:
            return {
                "experiences": db.execute("SELECT COUNT(*) FROM experiences").fetchone()[0],
                "lessons": db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0],
                "performance": db.execute("SELECT COUNT(*) FROM performance").fetchone()[0],
            }
