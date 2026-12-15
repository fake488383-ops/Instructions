"""Read-only project inventory helpers."""
from __future__ import annotations

from pathlib import Path
from typing import Any


def analyze_project(root: str | Path) -> dict[str, Any]:
    project_root = Path(root).expanduser().resolve()
    if not project_root.is_dir():
        raise NotADirectoryError(project_root)
    files: list[str] = []
    directories: list[str] = []
    for item in project_root.iterdir():
        (directories if item.is_dir() else files).append(item.name)
    return {
        "root": str(project_root),
        "directories": sorted(directories),
        "files": sorted(files),
        "analysis_scope": "Top-level read-only inventory; deeper inspection is task-specific.",
    }
