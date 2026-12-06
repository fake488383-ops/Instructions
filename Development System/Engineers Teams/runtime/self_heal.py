"""Bounded repair for framework-owned derived state only."""
from __future__ import annotations
from pathlib import Path
from typing import Any

ALLOWED_REPAIRS = {"rebuild_role_index", "recreate_runtime_directory"}

def repair_framework_state(engineers_root: Path, runtime_dir: Path, requested: list[str] | None = None) -> dict[str, Any]:
    actions = requested or ["recreate_runtime_directory", "rebuild_role_index"]
    unknown = sorted(set(actions) - ALLOWED_REPAIRS)
    if unknown:
        raise ValueError("Unsafe or unsupported repair actions: " + ", ".join(unknown))
    results = []
    for action in actions:
        if action == "recreate_runtime_directory":
            runtime_dir.mkdir(parents=True, exist_ok=True)
            results.append({"action": action, "status": "PASS", "detail": "Framework runtime directory exists."})
        elif action == "rebuild_role_index":
            cache = runtime_dir / "role_index.json"
            from role_index import build_role_index
            index = build_role_index(engineers_root, cache_path=cache, expected_count=27)
            results.append({"action": action, "status": "PASS", "detail": f"Rebuilt index for {index['engineer_count']} roles."})
    return {"status": "PASS" if all(x["status"] == "PASS" for x in results) else "FAIL", "repairs": results,
            "safety": "Only framework-owned derived cache/runtime state was changed; no project source, user data, tools or dependencies were modified."}
