"""Small persistent, evidence-backed experience store for the Engineer Team.

This stores reusable lessons, not transcripts or credentials. The connected
runtime invokes these functions; this module does not activate AI agents.
"""
from __future__ import annotations

import json
import os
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


def retrieve_lessons(engineer: str, *, domain: str | None = None,
                     include_proposals: bool = False,
                     store_path: str | Path = DEFAULT_STORE) -> list[dict[str, Any]]:
    """Return validated lessons for an Engineer; proposals are opt-in."""
    if not engineer.strip():
        raise ValueError("engineer is required.")
    data = _read(Path(store_path))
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
    """Atomically persist one reusable lesson with traceable evidence."""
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
    data = _read(path)
    identity = (task_id, engineer, domain, lesson.strip(), evidence_ref.strip())
    for existing in data["lessons"]:
        key = (existing.get("task_id"), existing.get("engineer"), existing.get("domain"),
               existing.get("lesson"), existing.get("evidence_ref"))
        if key == identity:
            return {"status": "DUPLICATE", "lesson": existing}
    item = {**fields, "lesson": lesson.strip(), "evidence_ref": evidence_ref.strip(),
            "validation_status": status, "recorded_at": datetime.now(timezone.utc).isoformat()}
    data["lessons"].append(item)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, path)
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
