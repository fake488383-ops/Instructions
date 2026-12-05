"""Evidence-led, project-discovered QA scope; never a fixed product test checklist."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

SKIP_DIRS = {
    ".git", ".venv", "venv", "env", "__pycache__", "node_modules",
    "build", "builds", "dist", "target", ".cache", ".pytest_cache",
    ".mypy_cache", ".idea", ".vscode", "vendor",
}
SOURCE_SUFFIXES = {
    ".py", ".pyi", ".js", ".jsx", ".ts", ".tsx", ".html", ".css",
    ".cpp", ".cc", ".c", ".h", ".hpp", ".cmake", ".pro", ".pri",
    ".json", ".yaml", ".yml", ".toml", ".xml", ".sql", ".txt",
}
TEST_NAME = re.compile(r"(^test_.*\.py$|.*_test\.py$|.*\.(test|spec)\.[^.]+$)", re.I)
SECRET_NAME = re.compile(r"(^\.env($|\.)|secret|credential|token|private.?key)", re.I)
UI_PATTERNS = {
    "html_controls": re.compile(r"<\s*(button|input|select|textarea|a)\b", re.I),
    "dom_events": re.compile(r"\baddEventListener\s*\(", re.I),
    "qt_webchannel": re.compile(r"\bQWebChannel\b|\bqt\.webChannelTransport\b"),
    "qt_signals_slots": re.compile(r"\b(signals|slots|Q_INVOKABLE|connect\s*\()"),
    "api_routes": re.compile(r"@\w+\.(get|post|put|patch|delete)\s*\(|\b(route|router)\.(get|post|put|patch|delete)\s*\(", re.I),
}


def _git_changes(root: Path, base: str | None) -> tuple[list[str], str | None]:
    command = ["git", "-C", str(root), "diff", "--name-only"]
    if base:
        command.append(f"{base}...HEAD")
    try:
        diff = subprocess.run(command, capture_output=True, text=True, timeout=15, check=False)
        if diff.returncode:
            return [], diff.stderr.strip() or "git diff unavailable"
        changed = {line.strip().replace("\\", "/") for line in diff.stdout.splitlines() if line.strip()}
        status = subprocess.run(
            ["git", "-C", str(root), "status", "--short"],
            capture_output=True, text=True, timeout=15, check=False,
        )
        if status.returncode == 0:
            for line in status.stdout.splitlines():
                value = line[3:].strip().strip('"').replace("\\", "/")
                if value:
                    changed.add(value)
        return sorted(changed), None
    except (OSError, subprocess.TimeoutExpired) as exc:
        return [], str(exc)


def _inventory(root: Path) -> list[Path]:
    found: list[Path] = []
    for current, dirs, files in __import__("os").walk(root, followlinks=False):
        current_path = Path(current)
        dirs[:] = sorted(
            name for name in dirs
            if name not in SKIP_DIRS and not (current_path / name).is_symlink()
        )
        for name in sorted(files):
            path = current_path / name
            if path.is_symlink() or SECRET_NAME.search(name):
                continue
            if path.suffix.lower() in SOURCE_SUFFIXES or TEST_NAME.match(name):
                found.append(path)
    return found


def discover_test_scope(
    project_root: str | Path,
    *,
    task_description: str = "",
    changed_files: list[str] | None = None,
    base: str | None = None,
) -> dict[str, Any]:
    """Discover source/UI/API/build/test evidence to guide task-specific QA planning.

    This function inventories evidence only. It does not invent test cases, execute tests,
    launch a GUI, or claim that a discovered test is relevant or has passed.
    """
    root = Path(project_root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Project root is not a directory: {root}")

    inventory = _inventory(root)
    git_error = None
    if changed_files is None:
        changed, git_error = _git_changes(root, base)
        if changed:
            scope_mode = "CHANGED_FILES"
        else:
            changed = [p.relative_to(root).as_posix() for p in inventory]
            scope_mode = "FULL_DISCOVERY"
    else:
        changed = sorted({
            str(item).replace("\\", "/").strip()
            for item in changed_files if isinstance(item, str) and item.strip()
        })
        scope_mode = "CHANGED_FILES" if changed else "FULL_DISCOVERY"
        if not changed:
            changed = [p.relative_to(root).as_posix() for p in inventory]

    by_relative = {p.relative_to(root).as_posix(): p for p in inventory}
    scoped_paths = [by_relative[item] for item in changed if item in by_relative]
    if not scoped_paths:
        scoped_paths = inventory

    source_files = []
    test_files = []
    marker_counts: dict[str, int] = {name: 0 for name in UI_PATTERNS}
    detected_surfaces: set[str] = set()
    feature_evidence: list[dict[str, str]] = []

    for path in inventory:
        relative = path.relative_to(root).as_posix()
        if TEST_NAME.match(path.name) or "tests" in {part.lower() for part in path.parts}:
            test_files.append(relative)
        elif path.suffix.lower() in SOURCE_SUFFIXES:
            source_files.append(relative)

    for path in scoped_paths:
        relative = path.relative_to(root).as_posix()
        suffix = path.suffix.lower()
        if suffix in {".html", ".css", ".js", ".jsx", ".ts", ".tsx"}:
            detected_surfaces.add("frontend")
        if suffix in {".cpp", ".cc", ".c", ".h", ".hpp", ".pro", ".pri", ".cmake"}:
            detected_surfaces.add("native_or_build")
        if suffix == ".py":
            detected_surfaces.add("python")
        if path.name.lower() in {"cmakelists.txt", "cmakepresets.json", "pyproject.toml", "package.json"}:
            detected_surfaces.add("project_configuration")
        try:
            if path.stat().st_size > 1_000_000:
                continue
            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for marker, pattern in UI_PATTERNS.items():
            count = len(pattern.findall(content))
            marker_counts[marker] += count
            if count:
                feature_evidence.append({
                    "file": relative,
                    "evidence_type": marker,
                    "observed_count": str(count),
                })

    if any(marker_counts[name] for name in ("html_controls", "dom_events", "qt_webchannel")):
        detected_surfaces.add("interactive_ui")
    if marker_counts["qt_signals_slots"]:
        detected_surfaces.add("native_ui_bridge")
    if marker_counts["api_routes"]:
        detected_surfaces.add("api_surface")

    build_files = [
        p.relative_to(root).as_posix() for p in inventory
        if p.name.lower() in {"cmakelists.txt", "cmakepresets.json", "makefile"}
        or p.suffix.lower() in {".pro", ".pri"}
    ]
    discovered_presets: list[str] = []
    presets_path = root / "CMakePresets.json"
    if presets_path.is_file():
        try:
            presets = json.loads(presets_path.read_text(encoding="utf-8"))
            discovered_presets = [
                str(item.get("name")) for item in presets.get("configurePresets", [])
                if isinstance(item, dict) and item.get("name")
            ]
        except (OSError, json.JSONDecodeError, AttributeError):
            discovered_presets = []

    return {
        "schema_version": 1,
        "status": "DISCOVERED",
        "project_root": str(root),
        "task_description": task_description,
        "scope_mode": scope_mode,
        "changed_files": changed,
        "changed_source_files": [p for p in changed if p in by_relative],
        "source_inventory_count": len(source_files),
        "test_inventory_count": len(test_files),
        "discovered_test_files": sorted(test_files),
        "build_configuration_files": sorted(build_files),
        "cmake_configure_presets": discovered_presets,
        "detected_surfaces": sorted(detected_surfaces),
        "observed_markers": marker_counts,
        "feature_evidence": feature_evidence,
        "git_discovery_warning": git_error,
        "planning_rule": (
            "QA must inspect the discovered implementation and task acceptance criteria, "
            "then derive feature-specific scenarios dynamically. This inventory is not a test plan."
        ),
        "limitations": [
            "Static inventory cannot prove runtime behavior, test relevance, UI reachability, or test execution.",
            "A host with GUI/audio/device access is required for corresponding real interaction checks.",
            "If change impact is unknown or discovery is incomplete, broaden regression rather than assuming no impact.",
        ],
    }


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser(description="Discover project evidence for task-specific QA planning.")
    parser.add_argument("--root", required=True, help="Verified project root")
    parser.add_argument("--task", default="", help="User task description")
    parser.add_argument("--base", default=None, help="Optional Git base ref for changed-file discovery")
    parser.add_argument("--changed", nargs="*", default=None, help="Explicit changed paths; omit to inspect Git state")
    args = parser.parse_args()
    print(json.dumps(discover_test_scope(
        args.root, task_description=args.task, changed_files=args.changed, base=args.base
    ), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
