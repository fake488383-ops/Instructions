#!/usr/bin/env python3
"""Read-only cloud checks for the Intelligent Agent repository."""

from __future__ import annotations

import json
import os
from pathlib import Path
import sys

SOURCE = Path("/source")
ENGINEERS = SOURCE / "Engineer Team"
EXPECTED_ENGINEERS = 25

def main() -> int:
    checks: dict[str, object] = {}
    if not ENGINEERS.is_dir():
        checks["engineer_team_directory"] = "FAIL"
        print(json.dumps(checks, indent=2))
        return 1

    engineer_dirs = sorted(p.name for p in ENGINEERS.iterdir() if p.is_dir())
    checks["engineer_directory_count"] = len(engineer_dirs)
    checks["engineer_count"] = "PASS" if len(engineer_dirs) == EXPECTED_ENGINEERS else "FAIL"

    mcp_server = SOURCE / "MCP Server" / "server.py"
    checks["mcp_server_file"] = "PASS" if mcp_server.is_file() else "FAIL"

    python_files = sorted(SOURCE.rglob("*.py"))
    syntax_errors: list[str] = []
    for path in python_files:
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except (SyntaxError, UnicodeDecodeError, OSError) as exc:
            syntax_errors.append(f"{path.relative_to(SOURCE)}: {exc}")

    checks["python_files_checked"] = len(python_files)
    checks["python_syntax"] = "PASS" if not syntax_errors else "FAIL"
    checks["syntax_errors"] = syntax_errors
    checks["engineer_directories"] = engineer_dirs

    passed = (
        checks["engineer_count"] == "PASS"
        and checks["mcp_server_file"] == "PASS"
        and checks["python_syntax"] == "PASS"
    )
    checks["overall"] = "PASS" if passed else "FAIL"
    print(json.dumps(checks, indent=2))
    return 0 if passed else 1

if __name__ == "__main__":
    raise SystemExit(main())
