"""Evidence-backed learning store for the Architecture Engineer.

This module deliberately does not pretend to discover or execute skills. The
connected IDE agent performs domain reasoning and authorized work; this module
only persists completed outcomes and validated lessons for later retrieval.
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

DEFAULT_DB = Path(__file__).resolve().parent / "architecture_learning.sqlite3"
VALID_STATUSES = {"PASS", "FAIL", "PARTIAL", "NO_CHANGE", "BLOCKED"}


def _connect(path: str | Path = DEFAULT_DB) -> sqlite3.Connection:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(str(target))
    db.execute(
        """CREATE TABLE IF NOT EXISTS experiences (
            id INTEGER PRIMARY KEY,
            task TEXT NOT NULL,
            outcome TEXT NOT NULL,
            status TEXT NOT NULL,
            evidence TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    db.execute(
        """CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY,
            lesson TEXT NOT NULL,
            evidence TEXT NOT NULL,
            context TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    db.execute(
        """CREATE TABLE IF NOT EXISTS performance (
            id INTEGER PRIMARY KEY,
            task TEXT NOT NULL,
            metrics TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    return db


def record_experience(
    task: str,
    outcome: str,
    status: str,
    evidence: list[str],
    *,
    path: str | Path = DEFAULT_DB,
) -> int:
    """Persist a completed task; PASS is rejected without evidence."""
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string")
    if not isinstance(outcome, str) or not outcome.strip():
        raise ValueError("outcome must be a non-empty string")
    if status not in VALID_STATUSES:
        raise ValueError("unsupported task status")
    if not isinstance(evidence, list) or any(not isinstance(x, str) or not x.strip() for x in evidence):
        raise ValueError("evidence must be a list of non-empty references")
    if status == "PASS" and not evidence:
        raise ValueError("PASS requires reproducible evidence")
    with _connect(path) as db:
        cursor = db.execute(
            "INSERT INTO experiences(task,outcome,status,evidence) VALUES(?,?,?,?)",
            (task.strip(), outcome.strip(), status, json.dumps(evidence)),
        )
        return int(cursor.lastrowid)


def record_validated_lesson(
    lesson: str,
    evidence: list[str],
    *,
    context: dict[str, Any] | None = None,
    path: str | Path = DEFAULT_DB,
) -> int:
    """Persist only lessons accompanied by inspectable evidence."""
    if not isinstance(lesson, str) or not lesson.strip():
        raise ValueError("lesson must be a non-empty string")
    if not isinstance(evidence, list) or not evidence or any(not isinstance(x, str) or not x.strip() for x in evidence):
        raise ValueError("a validated lesson requires non-empty evidence references")
    with _connect(path) as db:
        cursor = db.execute(
            "INSERT INTO lessons(lesson,evidence,context) VALUES(?,?,?)",
            (lesson.strip(), json.dumps(evidence), json.dumps(context or {}, ensure_ascii=False)),
        )
        return int(cursor.lastrowid)


def record_performance(
    task: str,
    metrics: dict[str, Any],
    *,
    path: str | Path = DEFAULT_DB,
) -> int:
    if not isinstance(task, str) or not task.strip() or not isinstance(metrics, dict) or not metrics:
        raise ValueError("task and non-empty metrics are required")
    with _connect(path) as db:
        cursor = db.execute(
            "INSERT INTO performance(task,metrics) VALUES(?,?)",
            (task.strip(), json.dumps(metrics, ensure_ascii=False)),
        )
        return int(cursor.lastrowid)


def get_verified_lessons(
    *,
    limit: int = 100,
    path: str | Path = DEFAULT_DB,
) -> list[dict[str, Any]]:
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer")
    with _connect(path) as db:
        rows = db.execute(
            "SELECT id,lesson,evidence,context,created_at FROM lessons ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [
        {"id": row[0], "lesson": row[1], "evidence": json.loads(row[2]),
         "context": json.loads(row[3]), "created_at": row[4]}
        for row in rows
    ]


def get_experiences(
    *,
    limit: int = 100,
    path: str | Path = DEFAULT_DB,
) -> list[dict[str, Any]]:
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer")
    with _connect(path) as db:
        rows = db.execute(
            "SELECT id,task,outcome,status,evidence,created_at FROM experiences ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [
        {"id": row[0], "task": row[1], "outcome": row[2], "status": row[3],
         "evidence": json.loads(row[4]), "created_at": row[5]}
        for row in rows
    ]
