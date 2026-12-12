"""Read-only project structure and manifest inspection."""
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".state", "build", "dist", "out"}
MANIFESTS = {"pyproject.toml", "requirements.txt", "package.json", "CMakeLists.txt", "Cargo.toml", "go.mod"}

def inspect_project(project_root: str, max_entries: int = 500) -> dict[str, Any]:
    root = Path(project_root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError("project_root must be an existing directory")
    limit = max(1, min(int(max_entries), 5000))
    entries, manifests = [], []
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if len(entries) >= limit:
            break
        rel = path.relative_to(root).as_posix()
        entries.append({"path": rel, "kind": "directory" if path.is_dir() else "file"})
        if path.is_file() and path.name in MANIFESTS:
            manifests.append(rel)
    return {"root": str(root), "entries": entries, "manifest_paths": manifests,
            "truncated": len(entries) >= limit, "inspection": "READ_ONLY_PATH_METADATA"}
