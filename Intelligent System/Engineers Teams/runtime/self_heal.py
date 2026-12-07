"""Bounded repair for framework-owned derived state only."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ALLOWED_REPAIRS = {"rebuild_role_index", "recreate_runtime_directory"}


def repair_framework_state(
    engineers_root: Path,
    runtime_dir: Path,
    requested: list[str] | None = None,
) -> dict[str, Any]:
    """Repair only framework-owned runtime state and derived role metadata."""
    engineers_root = Path(engineers_root).resolve()
    runtime_dir = Path(runtime_dir).resolve()
    actions = requested or ["recreate_runtime_directory", "rebuild_role_index"]
    unknown = sorted(set(actions) - ALLOWED_REPAIRS)
    if unknown:
        raise ValueError("Unsafe or unsupported repair actions: " + ", ".join(unknown))

    expected_count = None
    if "rebuild_role_index" in actions:
        manifest_path = engineers_root / "FRAMEWORK_PACKAGE_MANIFEST.json"
        if not manifest_path.is_file():
            raise FileNotFoundError(f"Framework manifest missing: {manifest_path}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        expected_count = int(manifest.get("canonical_engineer_count", 0))
        if expected_count != 14:
            raise ValueError(f"Manifest canonical_engineer_count must be 14; found {expected_count}")

    results: list[dict[str, str]] = []
    for action in actions:
        if action == "recreate_runtime_directory":
            runtime_dir.mkdir(parents=True, exist_ok=True)
            results.append({
                "action": action,
                "status": "PASS",
                "detail": "Framework-owned runtime directory exists.",
            })
        elif action == "rebuild_role_index":
            from role_index import build_role_index

            index = build_role_index(
                engineers_root,
                cache_path=runtime_dir / "role_index.json",
                expected_count=int(expected_count),
            )
            results.append({
                "action": action,
                "status": "PASS",
                "detail": f"Rebuilt index for {index['engineer_count']} canonical roles.",
            })

    return {
        "status": "PASS" if all(item["status"] == "PASS" for item in results) else "FAIL",
        "repairs": results,
        "safety": (
            "Only framework-owned runtime state and the derived role-index cache were changed; "
            "project source, user data, tools and dependencies were not modified."
        ),
    }
