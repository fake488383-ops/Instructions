"""Read-only project weakness discovery and optimization planning.

The connected MCP AI Agent performs approved implementation. This module never
edits project files, installs packages, launches processes, or changes policy.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
from typing import Any

EXCLUDED = {".git", ".venv", "venv", "__pycache__", "node_modules", "build",
            "dist", ".idea", ".vs", "Tools", "qa-evidence"}
SOURCE_SUFFIXES = {".py", ".js", ".jsx", ".ts", ".tsx", ".cpp", ".cc", ".c",
                   ".h", ".hpp", ".cs", ".java", ".go", ".rs"}
CONFIG_SUFFIXES = {".json", ".toml", ".yaml", ".yml"}
MAX_FILE_BYTES = 2_000_000
LARGE_FILE_LINES = 800


def _inside(root: Path, candidate: Path) -> bool:
    try:
        candidate.resolve().relative_to(root.resolve())
        return True
    except (OSError, ValueError):
        return False


def audit_project(project_root: Path, telemetry_path: Path | None = None) -> dict[str, Any]:
    root = project_root.expanduser().resolve()
    if not root.is_dir():
        raise ValueError("project_root valid existing directory hona chahiye.")

    findings: list[dict[str, Any]] = []
    files_seen = 0
    source_files = 0
    syntax_checked = 0
    hashes: dict[str, str] = {}
    telemetry: dict[str, Any] = {}

    def add(code: str, severity: str, confidence: str, path: str,
            evidence: str, recommendation: str, risk: str = "LOW") -> None:
        findings.append({"code": code, "severity": severity, "confidence": confidence,
                         "path": path, "evidence": evidence,
                         "recommendation": recommendation, "change_risk": risk})

    for path in root.rglob("*"):
        if files_seen >= 20000:
            add("SCAN_LIMIT_REACHED", "INFO", "HIGH", ".", "20,000 relevant files scanned; remaining files skipped.",
                "Narrow the audit scope or run a targeted audit for the remaining project area.")
            break
        if not path.is_file() or not _inside(root, path) or any(part in EXCLUDED for part in path.relative_to(root).parts):
            continue
        try:
            size = path.stat().st_size
            if size > MAX_FILE_BYTES:
                add("LARGE_BINARY_OR_SOURCE_FILE", "MEDIUM", "HIGH",
                    path.relative_to(root).as_posix(), f"{size} bytes",
                    "Inspect whether generated/vendor data should be excluded or large source should be modularized.")
                continue
            if path.suffix.lower() not in SOURCE_SUFFIXES | CONFIG_SUFFIXES | {".md"}:
                continue
            raw = path.read_bytes()
            files_seen += 1
            digest = hashlib.sha256(raw).hexdigest()
            if digest in hashes and size >= 1024:
                add("DUPLICATE_CONTENT", "LOW", "HIGH", path.relative_to(root).as_posix(),
                    f"Identical content also found at {hashes[digest]}",
                    "Confirm whether duplication is intentional; consolidate only when ownership and references are clear.")
            else:
                hashes[digest] = path.relative_to(root).as_posix()
            text = raw.decode("utf-8")
            lines = text.splitlines()
            rel = path.relative_to(root).as_posix()
            if len(lines) > LARGE_FILE_LINES and path.suffix.lower() in SOURCE_SUFFIXES:
                add("OVERSIZED_SOURCE_FILE", "MEDIUM", "HIGH", rel, f"{len(lines)} lines",
                    "Profile hotspots first, then consider responsibility-based modularization.", "MEDIUM")
            if path.suffix.lower() == ".py":
                source_files += 1
                try:
                    ast.parse(text, filename=rel)
                    syntax_checked += 1
                except SyntaxError as exc:
                    add("PYTHON_SYNTAX_ERROR", "HIGH", "HIGH", rel,
                        f"Line {exc.lineno}: {exc.msg}",
                        "Repair syntax and run the affected unit tests.", "MEDIUM")
            elif path.suffix.lower() == ".json":
                try:
                    json.loads(text)
                except json.JSONDecodeError as exc:
                    add("INVALID_JSON", "HIGH", "HIGH", rel,
                        f"Line {exc.lineno}, column {exc.colno}: {exc.msg}",
                        "Correct JSON syntax and validate dependent configuration.", "MEDIUM")
            for marker in ("TODO", "FIXME", "XXX"):
                count = sum(1 for line in lines if marker in line)
                if count:
                    add("MAINTENANCE_DEBT", "LOW", "MEDIUM", rel,
                        f"{marker}: {count} occurrence(s)",
                        "Review whether this item represents a real defect or deferred work.")
        except (OSError, UnicodeDecodeError):
            continue

    if telemetry_path:
        tp = telemetry_path.expanduser().resolve()
        if _inside(root, tp) and tp.is_file():
            try:
                telemetry = json.loads(tp.read_text(encoding="utf-8"))
                if not isinstance(telemetry, dict):
                    telemetry = {}
            except (OSError, json.JSONDecodeError):
                add("INVALID_TELEMETRY", "LOW", "HIGH",
                    tp.relative_to(root).as_posix(), "Telemetry JSON could not be read.",
                    "Repair or regenerate the optional telemetry file.")
                telemetry = {}
        else:
            add("TELEMETRY_UNAVAILABLE", "INFO", "HIGH", str(telemetry_path),
                "No in-project telemetry file was supplied or found.",
                "Collect task duration, test duration, CPU/RAM and startup metrics before making performance claims.")

    rank = {"HIGH": 3, "MEDIUM": 2, "LOW": 1, "INFO": 0}
    findings.sort(key=lambda item: (rank[item["severity"]], item["confidence"] == "HIGH"), reverse=True)
    return {
        "status": "AUDIT_COMPLETE",
        "mode": "READ_ONLY",
        "project_root": str(root),
        "inventory": {"files_scanned": files_seen, "source_files": source_files,
                      "python_files_syntax_checked": syntax_checked},
        "findings_count": len(findings),
        "findings": findings,
        "telemetry": telemetry,
        "limitations": [
            "Static heuristics do not prove a runtime defect or performance bottleneck.",
            "No source files, dependencies, processes, permissions or settings were changed.",
            "Security and performance conclusions require suitable dedicated scanners and measured runtime evidence."
        ],
        "next_step": "Connected AI Agent reviews findings, implements only safe in-scope improvements, then invokes both QA stages."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--telemetry", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit_project(args.project_root, args.telemetry), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
