"""Safe 30-day cleanup for Intelligent Agent-managed runtime data.

This module deliberately refuses paths outside the configured runtime root and
never follows symlinks. Tool uninstall decisions are handled separately by
Intelligent Engine after checking tool ownership, dependencies, active tasks,
and shared QA usage; this module never uninstalls software.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
import os

from config import (
    AGENT_ROOT, RETENTION_DAYS, RUNTIME_ROOT, REPORTS_ROOT, TASKS_ROOT,
    TEMP_ROOT, LOGS_ROOT, ARTIFACTS_ROOT,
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
                    if stat.st_mtime <= cutoff:
                        size = stat.st_size
                        path.unlink()
                        result.deleted += 1
                        result.reclaimed_bytes += size
                    else:
                        result.retained_recent += 1
                except OSError as exc:
                    result.errors.append(f"{path}: {exc}")
    return result
