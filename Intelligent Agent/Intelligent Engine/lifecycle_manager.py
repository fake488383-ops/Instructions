"""Safe 30-day cleanup for Intelligent Agent-managed runtime data.

This module deliberately refuses paths outside the configured runtime root and
never follows symlinks. Tool uninstall decisions are handled separately by
Intelligent Engine after checking tool ownership, dependencies, active tasks,
and shared QA usage; this module never uninstalls software.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
import os
import json

from config import (
    AGENT_ROOT, RETENTION_DAYS, RUNTIME_ROOT, REPORTS_ROOT, TASKS_ROOT,
    TEMP_ROOT, LOGS_ROOT, ARTIFACTS_ROOT, CLEANUP_INTERVAL_HOURS,
)

@dataclass
class CleanupResult:
    scanned: int
    deleted: int
    reclaimed_bytes: int
    retained_recent: int
    errors: list[str]


def _is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve(strict=False).relative_to(root.resolve(strict=False))
        return True
    except ValueError:
        return False


def _closed_task_is_expired(path: Path, cutoff: float) -> bool:
    """Only expire task records with explicit closed status and closure timestamp."""
    if path.suffix.lower() != ".json":
        return False
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        status = str(payload.get("status", "")).upper()
        closed_at = payload.get("closed_at") or payload.get("completed_at")
        if status not in {"COMPLETED", "CLOSED"} or not closed_at:
            return False
        closed = datetime.fromisoformat(closed_at)
        if closed.tzinfo is None:
            closed = closed.replace(tzinfo=timezone.utc)
        return closed.timestamp() <= cutoff
    except (OSError, ValueError, TypeError, AttributeError):
        return False


def cleanup_expired_runtime_data(now: datetime | None = None) -> CleanupResult:
    """Delete files older than 30 days from approved runtime data directories."""
    now = now or datetime.now(timezone.utc)
    cutoff = now.timestamp() - timedelta(days=RETENTION_DAYS).total_seconds()
    allowed_roots = (REPORTS_ROOT, TASKS_ROOT, TEMP_ROOT, LOGS_ROOT, ARTIFACTS_ROOT)
    result = CleanupResult(0, 0, 0, 0, [])

    runtime_root = RUNTIME_ROOT.resolve(strict=False)
    if not _is_within(runtime_root, AGENT_ROOT):
        result.errors.append("Configured runtime root is outside Intelligent Engine.")
        return result

    for configured_root in allowed_roots:
        root = configured_root.resolve(strict=False)
        if not _is_within(root, runtime_root):
            result.errors.append(f"Refused out-of-scope cleanup root: {configured_root}")
            continue
        if not root.exists() or root.is_symlink():
            continue
        for current, dirs, files in os.walk(root, topdown=True, followlinks=False):
            current_path = Path(current)
            dirs[:] = [d for d in dirs if not (current_path / d).is_symlink()]
            for filename in files:
                path = current_path / filename
                result.scanned += 1
                try:
                    if path.is_symlink() or not path.is_file():
                        continue
                    stat = path.stat(follow_symlinks=False)
                    expired = _closed_task_is_expired(path, cutoff) if root == TASKS_ROOT.resolve(strict=False) else stat.st_mtime <= cutoff
                    if expired:
                        size = stat.st_size
                        path.unlink()
                        result.deleted += 1
                        result.reclaimed_bytes += size
                    else:
                        result.retained_recent += 1
                except OSError as exc:
                    result.errors.append(f"{path}: {exc}")
    return result


CLEANUP_STATE_PATH = RUNTIME_ROOT / "lifecycle" / "cleanup_state.json"


def run_due_cleanup(now: datetime | None = None, *, force: bool = False) -> dict:
    """Run cleanup at Engine startup/workflow entry when the 24-hour interval is due.

    This is an in-process due check, not an OS background scheduler. It runs when
    Intelligent Engine is invoked; it cannot run while the host/Engine is stopped.
    """
    current = now or datetime.now(timezone.utc)
    state: dict = {}
    try:
        loaded = json.loads(CLEANUP_STATE_PATH.read_text(encoding="utf-8"))
        if isinstance(loaded, dict):
            state = loaded
    except (OSError, ValueError, TypeError):
        state = {}

    last_success = state.get("last_successful_run_at")
    if not force and last_success:
        try:
            previous = datetime.fromisoformat(last_success)
            if previous.tzinfo is None:
                previous = previous.replace(tzinfo=timezone.utc)
            if current - previous < timedelta(hours=CLEANUP_INTERVAL_HOURS):
                return {
                    "status": "NOT_DUE",
                    "next_interval_hours": CLEANUP_INTERVAL_HOURS,
                    "last_successful_run_at": last_success,
                }
        except (TypeError, ValueError):
            pass

    result = cleanup_expired_runtime_data(current)
    state["last_attempt_at"] = current.astimezone(timezone.utc).isoformat()
    if not result.errors:
        state["last_successful_run_at"] = state["last_attempt_at"]
    state["last_result"] = asdict(result)
    CLEANUP_STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary = CLEANUP_STATE_PATH.with_suffix(".tmp")
    temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, CLEANUP_STATE_PATH)
    return {
        "status": "PASS" if not result.errors else "PARTIAL",
        "result": asdict(result),
        "last_successful_run_at": state.get("last_successful_run_at"),
        "execution_scope": "Engine startup/workflow entry only; no background run while Engine is stopped.",
    }
