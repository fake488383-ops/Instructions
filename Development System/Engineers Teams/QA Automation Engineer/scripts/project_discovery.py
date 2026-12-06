"""Read-only discovery of a host project and its installed 35-Engineer framework."""
from __future__ import annotations
import platform
import sys
from pathlib import Path
from typing import Any


def discover(root: str | Path) -> dict[str, Any]:
    repo = Path(root).expanduser().resolve()
    engineers_root = repo / "Engineering Team"
    governance_root = repo / "Governance Engine"
    roles = sorted(
        p for p in engineers_root.iterdir()
        if p.is_dir() and (p / "ENGINEER.md").is_file()
    ) if engineers_root.is_dir() else []
    return {
        "repository_root": str(repo),
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "framework_root_present": engineers_root.is_dir(),
        "engineers_root_present": engineers_root.is_dir(),
        "engineer_count": len(roles),
        "engineers": [p.name for p in roles],
        "governance_present": (governance_root / "README.md").is_file(),
        "reporting_policy_present": (governance_root / "Verification" / "REPORTING_POLICY.md").is_file(),
        "phase_workflow_present": (engineers_root / "PHASES_1_TO_5_IMPLEMENTATION.md").is_file(),
        "quality_runner_present": (engineers_root / "QA Automation Engineer" / "scripts" / "test_runner.py").is_file(),
        "git_metadata_present": (repo / ".git").exists(),
    }


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[3]))
    args = parser.parse_args()
    import json
    print(json.dumps(discover(args.root), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
