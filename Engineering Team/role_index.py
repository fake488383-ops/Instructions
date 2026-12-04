"""Incremental cache for the canonical 35-Engineer capability index."""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
REQUIRED_FILES = ("ENGINEER.md", "README.md", "CAPABILITY_PROFILE.json")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_role_index(
    engineers_root: str | Path,
    cache_path: str | Path | None = None,
    expected_count: int = 35,
) -> dict[str, Any]:
    root = Path(engineers_root).expanduser().resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Engineer directory not found: {root}")

    folders = sorted(
        p for p in root.iterdir()
        if p.is_dir() and (p / "ENGINEER.md").is_file()
    )
    if len(folders) != expected_count:
        raise ValueError(f"Expected {expected_count} Engineers; found {len(folders)}.")

    fingerprints: dict[str, dict[str, str]] = {}
    for folder in folders:
        missing = [name for name in REQUIRED_FILES if not (folder / name).is_file()]
        if missing:
            raise FileNotFoundError(f"{folder.name} missing required files: {', '.join(missing)}")
        fingerprints[folder.name] = {
            name: _sha256(folder / name) for name in REQUIRED_FILES
        }

    cache = Path(cache_path).expanduser().resolve() if cache_path else None
    if cache and cache.is_file():
        try:
            existing = json.loads(cache.read_text(encoding="utf-8"))
            if (
                existing.get("schema_version") == SCHEMA_VERSION
                and existing.get("engineers_root") == str(root)
                and existing.get("fingerprints") == fingerprints
                and len(existing.get("roles", [])) == expected_count
            ):
                return {**existing, "cache_status": "HIT"}
        except (OSError, json.JSONDecodeError, AttributeError):
            pass

    roles = []
    for folder in folders:
        profile = json.loads((folder / "CAPABILITY_PROFILE.json").read_text(encoding="utf-8"))
        if profile.get("engineer") != folder.name:
            raise ValueError(f"Engineer identity mismatch in {folder.name}/CAPABILITY_PROFILE.json")
        roles.append({
            "name": folder.name,
            "profile_id": profile.get("profile_id"),
            "domain_summary": profile.get("domain_summary", ""),
            "task_keywords": profile.get("task_keywords", []),
            "capabilities": profile.get("capabilities", []),
            "collaborates_with": profile.get("collaborates_with", []),
            "verification_focus": profile.get("verification_focus", []),
        })

    result = {
        "schema_version": SCHEMA_VERSION,
        "engineers_root": str(root),
        "engineer_count": len(roles),
        "fingerprints": fingerprints,
        "roles": roles,
        "cache_status": "REBUILT",
        "cache_scope": "role metadata only; full Engineer charters load only after role activation",
    }
    if cache:
        cache.parent.mkdir(parents=True, exist_ok=True)
        temporary = cache.with_name(cache.name + ".tmp")
        temporary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        os.replace(temporary, cache)
    return result
