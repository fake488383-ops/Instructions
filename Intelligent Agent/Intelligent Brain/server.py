"""HTTP API for Intelligent Brain.

This service accepts and tracks tasks for the Intelligent Agent.
It does not pretend to execute the Engineer workflow until an orchestration
runtime is connected. The MCP Server remains a thin communication gateway.
"""

from __future__ import annotations

import json
import os
import re
import sqlite3
from contextlib import contextmanager
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

BIND_HOST = os.environ.get("INTELLIGENT_BRAIN_HOST", "127.0.0.1")
BIND_PORT = int(os.environ.get("INTELLIGENT_BRAIN_PORT", "8765"))
DATA_DIR = Path(os.environ.get(
    "INTELLIGENT_BRAIN_DATA_DIR",
    str(Path(__file__).resolve().parent / "Runtime"),
))
DATABASE_PATH = DATA_DIR / "tasks.sqlite3"
MAX_BODY_BYTES = 1_048_576
TASK_ID_PATTERN = re.compile(r"^[0-9a-f]{32}$")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def connect_db() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH, timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            task_id TEXT PRIMARY KEY,
            task TEXT NOT NULL,
            project_root TEXT,
            status TEXT NOT NULL,
            orchestration_status TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )
    return connection


@contextmanager
def db_session():
    connection = connect_db()
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def task_record(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "task_id": row["task_id"],
        "task": row["task"],
        "project_root": row["project_root"],
        "status": row["status"],
        "orchestration_status": row["orchestration_status"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


class BrainRequestHandler(BaseHTTPRequestHandler):
    server_version = "IntelligentBrainHTTP/1.0"

    def log_message(self, format: str, *args: Any) -> None:
        # Keep normal task content out of console logs.
        print(f"[IntelligentBrain] {self.address_string()} - {format % args}")

    def send_json(self, status_code: int, payload: dict[str, Any]) -> None:
        encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(encoded)

    def read_json(self) -> dict[str, Any] | None:
        raw_length = self.headers.get("Content-Length", "")
        try:
            length = int(raw_length)
        except ValueError:
            self.send_json(411, {
                "status": "error",
                "code": "CONTENT_LENGTH_REQUIRED",
                "message": "A valid Content-Length header is required.",
            })
            return None

        if length < 0 or length > MAX_BODY_BYTES:
            self.send_json(413, {
                "status": "error",
                "code": "REQUEST_TOO_LARGE",
                "message": "Request body exceeds the 1 MiB limit.",
            })
            return None

        try:
            value = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self.send_json(400, {
                "status": "error",
                "code": "INVALID_JSON",
                "message": "Request body must contain valid UTF-8 JSON.",
            })
            return None

        if not isinstance(value, dict):
            self.send_json(400, {
                "status": "error",
                "code": "INVALID_BODY",
                "message": "Request body must be a JSON object.",
            })
            return None
        return value

    def do_GET(self) -> None:
        path = urlparse(self.path).path.rstrip("/") or "/"

        if path == "/health":
            self.send_json(200, {
                "status": "healthy",
                "service": "intelligent-brain",
                "api_version": "1.0",
                "timestamp": utc_now(),
                "capabilities": {
                    "health": "ready",
                    "task_intake": "ready",
                    "task_persistence": "ready",
                    "task_orchestration": "not_configured",
                    "engineer_activation": "not_configured",
                },
            })
            return

        prefix = "/tasks/"
        if path.startswith(prefix):
            task_id = path[len(prefix):]
            if not TASK_ID_PATTERN.fullmatch(task_id):
                self.send_json(400, {
                    "status": "error",
                    "code": "INVALID_TASK_ID",
                    "message": "Task ID format is invalid.",
                })
                return

            with db_session() as connection:
                row = connection.execute(
                    "SELECT * FROM tasks WHERE task_id = ?", (task_id,)
                ).fetchone()

            if row is None:
                self.send_json(404, {
                    "status": "error",
                    "code": "TASK_NOT_FOUND",
                    "message": "No task exists with the supplied task ID.",
                })
                return

            self.send_json(200, {"status": "success", "task": task_record(row)})
            return

        self.send_json(404, {
            "status": "error",
            "code": "NOT_FOUND",
            "message": "Endpoint not found.",
        })

    def do_POST(self) -> None:
        path = urlparse(self.path).path.rstrip("/")
        if path != "/tasks":
            self.send_json(404, {
                "status": "error",
                "code": "NOT_FOUND",
                "message": "Endpoint not found.",
            })
            return

        payload = self.read_json()
        if payload is None:
            return

        task = payload.get("task")
        project_root = payload.get("project_root", "")

        if not isinstance(task, str) or not task.strip():
            self.send_json(400, {
                "status": "error",
                "code": "INVALID_TASK",
                "message": "The task field must be a non-empty string.",
            })
            return
        if not isinstance(project_root, str):
            self.send_json(400, {
                "status": "error",
                "code": "INVALID_PROJECT_ROOT",
                "message": "The project_root field must be a string.",
            })
            return

        task_id = uuid.uuid4().hex
        timestamp = utc_now()
        # Accepted means safely received and persisted, not executed.
        with connect_db() as connection:
            connection.execute(
                """
                INSERT INTO tasks (
                    task_id, task, project_root, status,
                    orchestration_status, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    task_id,
                    task.strip(),
                    project_root.strip() or None,
                    "accepted",
                    "not_configured",
                    timestamp,
                    timestamp,
                ),
            )

        self.send_json(202, {
            "status": "accepted",
            "task_id": task_id,
            "task_status": "accepted",
            "orchestration_status": "not_configured",
            "message": (
                "Task received and persisted. Engineer orchestration is not "
                "configured yet; no implementation work has been started."
            ),
            "created_at": timestamp,
        })


def main() -> None:
    # Initialize storage before accepting requests.
    connect_db().close()
    server = ThreadingHTTPServer((BIND_HOST, BIND_PORT), BrainRequestHandler)
    print(
        f"Intelligent Brain API listening on http://{BIND_HOST}:{BIND_PORT}"
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Intelligent Brain API.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
