"""Read-only discovery of the current repository and 35 Engineer framework."""
from __future__ import annotations
import json, platform, sys
from pathlib import Path
from typing import Any

def discover(root: str | Path) -> dict[str, Any]:
    repo = Path(root).resolve()
    engineers_root = repo / "Engineers"
    roles = sorted(p for p in engineers_root.iterdir() if p.is_dir() and (p / "ENGINEER.md").is_file()) if engineers_root.is_dir() else []
    return {"repository_root": str(repo), "platform": platform.platform(), "python": sys.version.split()[0],
            "engineers_root_present": engineers_root.is_dir(), "engineer_count": len(roles),
            "engineers": [p.name for p in roles],
            "governance_present": (engineers_root / "ENGINEERING_GOVERNANCE.md").is_file(),
            "phase_workflow_present": (engineers_root / "PHASES_1_TO_5_IMPLEMENTATION.md").is_file(),
            "quality_runner_present": (engineers_root / "QA Automation Engineer/scripts/test_runner.py").is_file(),
            "git_metadata_present": (repo / ".git").exists()}

def main() -> int:
    import argparse
    parser = argparse.ArgumentParser(); parser.add_argument("--root", default=str(Path(__file__).resolve().parents[3]))
    args = parser.parse_args()
    print(json.dumps(discover(args.root), indent=2)); return 0

if __name__ == "__main__":
    raise SystemExit(main())
