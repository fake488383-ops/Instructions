"""Project architecture and file-placement policy helpers."""
from __future__ import annotations

from pathlib import Path


def inspect_project(root: str | Path) -> dict[str, object]:
    project_root = Path(root).expanduser().resolve()
    if not project_root.is_dir():
        raise NotADirectoryError(project_root)
    return {
        "project_root": str(project_root),
        "top_level_entries": sorted(item.name for item in project_root.iterdir()),
        "policy": (
            "Inspect existing conventions first. Reuse established architecture, naming, "
            "and locations; do not create duplicate or root-level clutter."
        ),
    }


def validate_destination(project_root: str | Path, destination: str | Path) -> Path:
    root = Path(project_root).expanduser().resolve()
    target = (root / destination).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Destination escapes the authorized project root.")
    return target
