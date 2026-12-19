"""Small persistent, evidence-backed experience store for the Engineer Team.

This stores reusable lessons, not transcripts or credentials. The connected
runtime invokes these functions; this module does not activate AI agents.
"""
from __future__ import annotations

import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_STORE = Path(__file__).resolve().parent / "experience" / "engineer_lessons.json"
VALIDATION_STATES = {"VALIDATED", "PROPOSAL"}


def _read(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"schema_version": 1, "lessons": []}
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or value.get("schema_version") != 1 or not isinstance(value.get("lessons"), list):
        raise ValueError("Experience store has an unsupported or invalid schema.")
    return value



@contextmanager
def _exclusive_store_lock(path: Path):
    """Cross-process lock for Windows and POSIX writers."""
    lock_path = path.with_name(path.name + ".lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            if handle.read(1) == b"":
                handle.write(b"0")
                handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
            try:
                yield
            finally:
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _atomic_write(path: Path, data: dict[str, Any]) -> None:
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n",
            prefix=f".{path.name}.", suffix=".tmp",
            dir=path.parent, delete=False,
        ) as handle:
            temporary_name = handle.name
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    finally:
        if temporary_name and os.path.exists(temporary_name):
            os.unlink(temporary_name)

def retrieve_lessons(engineer: str, *, domain: str | None = None,
                     include_proposals: bool = False,
                     store_path: str | Path = DEFAULT_STORE) -> list[dict[str, Any]]:
    """Return validated lessons for an Engineer; proposals are opt-in."""
    if not engineer.strip():
        raise ValueError("engineer is required.")
    path = Path(store_path)
    with _exclusive_store_lock(path):
        data = _read(path)
    results = []
    for item in data["lessons"]:
        if item.get("engineer") != engineer:
            continue
        if domain and item.get("domain") != domain:
            continue
        if item.get("validation_status") != "VALIDATED" and not include_proposals:
            continue
        results.append(item)
    return results


def record_lesson(*, task_id: str, engineer: str, domain: str, lesson: str,
                  evidence_ref: str, validation_status: str = "VALIDATED",
                  store_path: str | Path = DEFAULT_STORE) -> dict[str, Any]:
    """Persist one reusable lesson under a cross-process lock and atomic replace."""
    fields = {"task_id": task_id, "engineer": engineer, "domain": domain,
              "lesson": lesson, "evidence_ref": evidence_ref}
    if any(not isinstance(value, str) or not value.strip() for value in fields.values()):
        raise ValueError("task_id, engineer, domain, lesson, and evidence_ref are required.")
    status = validation_status.upper()
    if status not in VALIDATION_STATES:
        raise ValueError("validation_status must be VALIDATED or PROPOSAL.")
    if len(lesson) > 2000 or len(evidence_ref) > 1000:
        raise ValueError("Lesson or evidence reference exceeds the supported length.")
    path = Path(store_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    identity = (task_id, engineer, domain, lesson.strip(), evidence_ref.strip())
    with _exclusive_store_lock(path):
        data = _read(path)
        for existing in data["lessons"]:
            key = (existing.get("task_id"), existing.get("engineer"), existing.get("domain"),
                   existing.get("lesson"), existing.get("evidence_ref"))
            if key == identity:
                return {"status": "DUPLICATE", "lesson": existing}
        item = {**fields, "lesson": lesson.strip(), "evidence_ref": evidence_ref.strip(),
                "validation_status": status, "recorded_at": datetime.now(timezone.utc).isoformat()}
        data["lessons"].append(item)
        _atomic_write(path, data)
    return {"status": "STORED", "lesson": item}


def validate_store(store_path: str | Path = DEFAULT_STORE) -> dict[str, Any]:
    """Return a structural integrity summary without modifying the store."""
    data = _read(Path(store_path))
    invalid = [index for index, item in enumerate(data["lessons"])
               if not isinstance(item, dict)
               or item.get("validation_status") not in VALIDATION_STATES
               or not all(isinstance(item.get(key), str) and item.get(key).strip()
                          for key in ("task_id", "engineer", "domain", "lesson", "evidence_ref"))]
    return {"status": "PASS" if not invalid else "FAIL",
            "lesson_count": len(data["lessons"]), "invalid_entries": invalid}
