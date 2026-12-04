"""Incremental, read-only project inventory and technology evidence index."""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve()
ENGINEERS_ROOT = HERE.parent
SCHEMA_VERSION = 1
MAX_FILES = 20000
MAX_DEPTH = 10
MAX_HASH_BYTES = 2 * 1024 * 1024
IGNORED_DIRS = {
    ".git", ".cache", ".venv", "venv", "env", "__pycache__", "node_modules",
    "build", "builds", "dist", "target", "vendor", "Pods", "DerivedData",
    ".idea", ".next", ".dart_tool", ".pytest_cache", ".mypy_cache",
    ".ssh", ".aws", ".azure", ".gnupg", "secrets", "credentials",
}
SENSITIVE_NAMES = {
    ".env", ".env.local", ".env.production", ".env.development", "credentials.json",
    "secrets.json", "id_rsa", "id_ed25519", ".npmrc", ".pypirc", ".netrc",
    "service-account.json", "secrets.yaml", "secrets.yml",
}
TEXT_SUFFIXES = {
    ".py", ".pyi", ".js", ".jsx", ".ts", ".tsx", ".html", ".css",
    ".cpp", ".cc", ".c", ".h", ".hpp", ".cmake", ".txt", ".md",
    ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".xml",
    ".pro", ".pri", ".sql", ".sh", ".ps1", ".bat", ".cmd",
    ".cs", ".java", ".kt", ".go", ".rs", ".dart", ".swift",
}


def _inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except (OSError, ValueError):
        return False


def _hash_file(path: Path) -> str | None:
    try:
        if path.stat().st_size > MAX_HASH_BYTES:
            return None
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(128 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()
    except OSError:
        return None


def build_project_index(
    project_root: str | Path,
    cache_path: str | Path | None = None,
) -> dict[str, Any]:
    root = Path(project_root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Not a project directory: {root}")
    cache = Path(cache_path).expanduser().resolve() if cache_path else (
        root / "Governance Engine" / "Data" / ".cache" / "project_index.json"
    )
    if not _inside(cache, root):
        raise PermissionError("Project index cache must remain inside the project root.")

    previous = None
    if cache.is_file():
        try:
            candidate = json.loads(cache.read_text(encoding="utf-8"))
            if candidate.get("schema_version") == SCHEMA_VERSION and candidate.get("project_root") == str(root):
                previous = candidate
        except (OSError, json.JSONDecodeError, AttributeError):
            previous = None
    previous_files = previous.get("files", {}) if previous else {}

    current_files: dict[str, dict[str, Any]] = {}
    extensions: dict[str, int] = {}
    directories = set()
    top_level = set()
    marker_files = []
    scanned = 0
    truncated = False

    for current, dirs, files in os.walk(root, followlinks=False):
        current_path = Path(current)
        depth = len(current_path.relative_to(root).parts)
        dirs[:] = sorted(
            name for name in dirs
            if name not in IGNORED_DIRS and not (current_path / name).is_symlink()
        )
        if depth >= MAX_DEPTH:
            dirs[:] = []
        for filename in sorted(files):
            if scanned >= MAX_FILES:
                truncated = True
                break
            path = current_path / filename
            if path.is_symlink() or (filename.lower() in SENSITIVE_NAMES or filename.lower().startswith(".env")) or filename.lower().endswith((".pem", ".key", ".p12", ".pfx", ".keystore", ".jks")):
                continue
            try:
                stat = path.stat()
                relative = path.relative_to(root).as_posix()
            except OSError:
                continue
            scanned += 1
            suffix = path.suffix.lower()
            if suffix:
                extensions[suffix] = extensions.get(suffix, 0) + 1
            parent = path.parent.relative_to(root).as_posix()
            directories.add(parent)
            top_level.add(relative.split("/", 1)[0])
            if filename in {
                "AGENTS.md", "README.md", "CMakeLists.txt", "pyproject.toml",
                "requirements.txt", "package.json", "tsconfig.json", "Cargo.toml",
                "go.mod", "pom.xml", "build.gradle", "pubspec.yaml", "Makefile",
                "Dockerfile", "compose.yaml", "quality-gate.yml",
            }:
                marker_files.append(relative)

            old = previous_files.get(relative)
            same_metadata = (
                isinstance(old, dict)
                and old.get("size_bytes") == stat.st_size
                and old.get("mtime_ns") == stat.st_mtime_ns
            )
            if same_metadata:
                fingerprint = old.get("fingerprint")
            elif suffix in TEXT_SUFFIXES:
                fingerprint = _hash_file(path)
            else:
                fingerprint = None
            if not fingerprint:
                fingerprint = f"metadata:{stat.st_size}:{stat.st_mtime_ns}"
            current_files[relative] = {
                "size_bytes": stat.st_size,
                "mtime_ns": stat.st_mtime_ns,
                "fingerprint": fingerprint,
                "category": (
                    "test" if "test" in path.parts or filename.startswith("test_")
                    else "documentation" if suffix in {".md", ".rst", ".txt"}
                    else "source" if suffix in TEXT_SUFFIXES
                    else "asset_or_binary"
                ),
            }
        if truncated:
            break

    added = sorted(set(current_files) - set(previous_files))
    removed = sorted(set(previous_files) - set(current_files))
    changed = sorted(
        name for name in set(current_files) & set(previous_files)
        if current_files[name]["fingerprint"] != previous_files[name].get("fingerprint")
    )
    if previous and not added and not removed and not changed and not truncated:
        cache_status = "HIT"
    elif previous:
        cache_status = "PARTIAL_REFRESH"
    else:
        cache_status = "REBUILT"

    technology_detection = None
    if cache_status == "HIT" and previous:
        technology_detection = previous.get("technology_detection")
    if technology_detection is None or cache_status != "HIT":
        try:
            if str(ENGINEERS_ROOT) not in os.sys.path:
                os.sys.path.insert(0, str(ENGINEERS_ROOT))
            from project_technology_detector import detect_project
            technology_detection = detect_project(root)
        except Exception as exc:
            technology_detection = {"status": "NOT VERIFIED", "reason": str(exc)}

    result = {
        "schema_version": SCHEMA_VERSION,
        "project_root": str(root),
        "cache_status": cache_status,
        "file_count": len(current_files),
        "directory_count": len(directories),
        "top_level_entries": sorted(top_level),
        "extension_counts": dict(sorted(extensions.items())),
        "marker_files": sorted(marker_files)[:300],
        "files": current_files,
        "changes": {"added": added, "changed": changed, "removed": removed},
        "scan_truncated": truncated,
        "technology_detection": technology_detection,
        "safety": {
            "read_only": True,
            "executes_project_code": False,
            "network_access": False,
            "sensitive_file_contents_not_indexed": True,
            "max_files": MAX_FILES,
            "max_depth": MAX_DEPTH,
        },
    }
    cache.parent.mkdir(parents=True, exist_ok=True)
    temporary = cache.with_name(cache.name + ".tmp")
    temporary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, cache)
    return result


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(Path.cwd()))
    parser.add_argument("--output")
    args = parser.parse_args()
    try:
        result = build_project_index(args.root)
        rendered = json.dumps(result, indent=2)
        if args.output:
            Path(args.output).write_text(rendered + "\n", encoding="utf-8")
        print(rendered)
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
