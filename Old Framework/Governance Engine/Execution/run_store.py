"""Atomic, resumable Governance run checkpoints stored under Governance Engine/Data.

This store persists run state; it does not claim to monitor a provider in the
background. The host/controller must call checkpoint at each lifecycle transition.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
from pathlib import Path
from threading import RLock
from typing import Any

_RUN_ID = re.compile(r"^[A-Za-z0-9_-]{1,80}$")
_LOCK = RLock()
_TERMINAL = {"PASS", "FAIL", "PARTIAL", "BLOCKED", "NOT APPLICABLE"}


class RunStore:
    def __init__(self, data_root: str | Path):
        self.root = (Path(data_root).expanduser().resolve() / "runs").resolve()

    def _path(self, run_id: str) -> Path:
        if not isinstance(run_id, str) or not _RUN_ID.fullmatch(run_id):
            raise ValueError("run_id contains unsupported characters")
        path = (self.root / f"{run_id}.json").resolve()
        path.relative_to(self.root)
        return path

    def save(self, run: dict[str, Any]) -> Path:
        if not isinstance(run, dict) or not run.get("run_id"):
            raise ValueError("run must contain a run_id")
        target = self._path(str(run["run_id"]))
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(run, ensure_ascii=False, sort_keys=True, indent=2)
        with _LOCK:
            fd, temporary = tempfile.mkstemp(prefix=".run-", suffix=".tmp", dir=target.parent)
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temporary, target)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
        return target

    def load(self, run_id: str) -> dict[str, Any]:
        target = self._path(run_id)
        with _LOCK:
            data = json.loads(target.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("run_id") != run_id:
            raise ValueError("Stored run identity does not match requested run_id")
        return data

    def list_incomplete(self) -> list[dict[str, Any]]:
        if not self.root.is_dir():
            return []
        result = []
        for path in sorted(self.root.glob("*.json")):
            try:
                run = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(run, dict) and run.get("status") not in _TERMINAL:
                    result.append({
                        "run_id": run.get("run_id"),
                        "task_id": run.get("task_id"),
                        "status": run.get("status", "NOT VERIFIED"),
                        "started_at": run.get("started_at"),
                        "checkpoint_path": str(path),
                    })
            except (OSError, json.JSONDecodeError):
                continue
        return result
