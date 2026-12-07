"""Read-only discovery of the canonical 14-Engineer framework in a host project."""
from __future__ import annotations

import platform
import sys
from pathlib import Path
from typing import Any


def discover(root: str | Path) -> dict[str, Any]:
    repo = Path(root).expanduser().resolve()
    nested_framework = repo / "Intelligent System"
    framework_root = nested_framework if nested_framework.is_dir() else repo
    engineers_root = framework_root / "Engineers Teams"
    governance_root = framework_root / "Governance Engine"
    roles = sorted(
        path for path in engineers_root.iterdir()
        if path.is_dir() and (path / "ENGINEER.md").is_file()
    ) if engineers_root.is_dir() else []
    controller = governance_root / "governance_controller.py"
    completion_gate = governance_root / "completion_gate.json"
    return {
        "repository_root": str(repo),
        "framework_root": str(framework_root),
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "framework_root_present": framework_root.is_dir() and engineers_root.is_dir(),
        "engineers_root_present": engineers_root.is_dir(),
        "engineer_count": len(roles),
        "expected_engineer_count": 14,
        "engineers": [path.name for path in roles],
        "governance_present": (governance_root / "README.md").is_file(),
        "governance_controller_present": controller.is_file(),
        "completion_gate_present": completion_gate.is_file(),
        "phase_workflow_present": (engineers_root / "CONTINUOUS_ENGINEERING_WORKFLOW.md").is_file(),
        "quality_runner_present": (
            engineers_root / "QA Automation Engineer" / "scripts" / "test_runner.py"
        ).is_file(),
        "git_metadata_present": (repo / ".git").exists(),
    }


def main() -> int:
    import argparse
    import json

    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[4]))
    args = parser.parse_args()
    print(json.dumps(discover(args.root), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
