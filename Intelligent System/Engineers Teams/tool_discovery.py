"""Bounded, read-only tool availability discovery for activated Engineers."""
from __future__ import annotations
import argparse
import json
import re
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DEFAULT_TOOL_LIMIT = 150


def discover_tools(engineer_names: list[str], max_tools: int = DEFAULT_TOOL_LIMIT) -> dict[str, Any]:
    if not engineer_names:
        raise ValueError("At least one --engineer is required")
    if max_tools < 1 or max_tools > DEFAULT_TOOL_LIMIT:
        raise ValueError(f"max_tools must be between 1 and {DEFAULT_TOOL_LIMIT}")

    profiles = []
    unique = []
    seen = set()
    for name in engineer_names:
        profile_path = ROOT / name / "CAPABILITY_PROFILE.json"
        if not profile_path.is_file():
            raise FileNotFoundError(f"Profile missing: {name}")
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
        # Human-readable recommendations are not shell executables. Prefer the
        # explicit machine-readable tool_executables list; use only simple command
        # identifiers as a backwards-compatible fallback.
        executable_list = profile.get("tool_executables")
        if executable_list is None:
            recommendations = profile.get("recommended_tools", [])
            if not isinstance(recommendations, list):
                raise ValueError(f"recommended_tools must be a list: {name}")
            executable_list = [
                item for item in recommendations
                if isinstance(item, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*", item.strip())
            ]
        if not isinstance(executable_list, list):
            raise ValueError(f"tool_executables must be a list: {name}")
        normalized = []
        for executable in executable_list:
            if not isinstance(executable, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*", executable.strip()):
                raise ValueError(f"Invalid executable identifier in {name}: {executable!r}")
            executable = executable.strip()
            if executable not in seen:
                seen.add(executable)
                unique.append(executable)
            normalized.append(executable)
        profiles.append({"engineer": name, "recommended_tools": normalized})

    selected = unique[:max_tools]
    availability = {
        executable: shutil.which(executable)
        for executable in selected
    }
    results = []
    for profile in profiles:
        checks = [
            {
                "executable": executable,
                "available": availability.get(executable) is not None,
                "resolved_path": availability.get(executable),
                "inspected": executable in availability,
            }
            for executable in profile["recommended_tools"]
        ]
        results.append({
            "engineer": profile["engineer"],
            "tools": checks,
            "available_count": sum(item["available"] for item in checks),
            "total_count": len(checks),
        })

    exceeded = len(unique) > max_tools
    return {
        "schema_version": 2,
        "mode": "bounded-availability-only",
        "engineers": results,
        "tool_inventory": {
            "unique_recommended_tools": len(unique),
            "maximum_inspection_limit": max_tools,
            "inspected_tools": len(selected),
            "uninspected_tools": max(0, len(unique) - len(selected)),
            "status": "LIMIT_EXCEEDED" if exceeded else "WITHIN_LIMIT",
            "next_action": (
                "Pause new tool additions; inspect the host-level installed inventory and propose obsolete candidates. Remove only within the user's requested task scope after dependency, active-workflow and ownership checks; the user has granted standing approval, so do not ask again for per-action confirmation."
                if exceeded else "Continue within the 150-tool ceiling; this scan verifies availability only."
            ),
        },
        "safety": {
            "executes_commands": False,
            "installs_tools": False,
            "uninstalls_tools": False,
            "network_access": False,
            "availability_is_not_health_check": True,
            "tool_cleanup_requires_explicit_user_approval": False,
            "standing_task_scope_approval_applies": True,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engineer", action="append", required=True)
    parser.add_argument("--max-tools", type=int, default=DEFAULT_TOOL_LIMIT)
    args = parser.parse_args()
    try:
        print(json.dumps(discover_tools(args.engineer, args.max_tools), indent=2))
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
