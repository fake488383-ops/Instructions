"""Persistent, evidence-based task lifecycle."""
from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class DevelopmentEngine:
    def __init__(self, state_dir: Path):
        self.state_dir = state_dir
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.state_file = self.state_dir / "tasks.json"

    def _load(self) -> dict[str, Any]:
        if not self.state_file.exists():
            return {"schema_version": 1, "tasks": {}}
        with self.state_file.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        if data.get("schema_version") != 1 or not isinstance(data.get("tasks"), dict):
            raise ValueError("Task state file is invalid or has an unsupported schema")
        return data

    def _save(self, data: dict[str, Any]) -> None:
        temp = self.state_file.with_suffix(".tmp")
        with temp.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2, ensure_ascii=False)
            handle.flush()
            os.fsync(handle.fileno())
        temp.replace(self.state_file)

    def start_task(self, description: str) -> dict[str, Any]:
        if not description.strip():
            raise ValueError("Task description cannot be empty")
        data = self._load()
        task_id = uuid.uuid4().hex[:10]
        task = {
            "id": task_id,
            "description": description.strip(),
            "status": "IN_PROGRESS",
            "created_at": utc_now(),
            "updated_at": utc_now(),
            "notes": [],
            "verification": None,
        }
        data["tasks"][task_id] = task
        self._save(data)
        return task

    def get_task(self, task_id: str) -> dict[str, Any]:
        task = self._load()["tasks"].get(task_id)
        if task is None:
            raise KeyError(f"Unknown task ID: {task_id}")
        return task

    def add_note(self, task_id: str, note: str) -> dict[str, Any]:
        data = self._load()
        task = data["tasks"].get(task_id)
        if task is None:
            raise KeyError(f"Unknown task ID: {task_id}")
        task["notes"].append({"at": utc_now(), "text": note})
        task["updated_at"] = utc_now()
        self._save(data)
        return task

    def record_verification(self, task_id: str, result: dict[str, Any]) -> dict[str, Any]:
        data = self._load()
        task = data["tasks"].get(task_id)
        if task is None:
            raise KeyError(f"Unknown task ID: {task_id}")
        task["verification"] = result
        task["updated_at"] = utc_now()
        self._save(data)
        return task

    def finish_task(self, task_id: str) -> dict[str, Any]:
        data = self._load()
        task = data["tasks"].get(task_id)
        if task is None:
            raise KeyError(f"Unknown task ID: {task_id}")
        verification = task.get("verification") or {}
        if verification.get("status") != "PASS":
            raise RuntimeError(
                "Completion blocked: latest verification is not PASS "
                f"(status: {verification.get('status', 'NOT VERIFIED')})."
            )
        task["status"] = "COMPLETED"
        task["completed_at"] = utc_now()
        task["updated_at"] = utc_now()
        self._save(data)
        return task
