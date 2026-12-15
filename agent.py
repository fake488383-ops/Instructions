"""Project-root launcher for the Intelligent Agent planning CLI.

This file is intentionally a thin entry point. Workflow policy and planning
remain owned by Intelligent Agent/Intelligent Engine.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
ENGINE_ENTRY = (
    PROJECT_ROOT
    / "Intelligent Agent"
    / "Intelligent Engine"
    / "agent.py"
)


def main(argv: list[str] | None = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    if not ENGINE_ENTRY.is_file():
        print(f"Intelligent Agent entry point not found: {ENGINE_ENTRY}", file=sys.stderr)
        return 2

    result = subprocess.run(
        [sys.executable, str(ENGINE_ENTRY), *arguments],
        cwd=str(ENGINE_ENTRY.parent),
        check=False,
    )
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
