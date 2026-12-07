"""Read-only changed-file impact analysis using Git metadata and Engineer ownership."""
from __future__ import annotations
import argparse, json, subprocess
from pathlib import Path
from typing import Any

def analyze(root: str | Path, base: str | None = None) -> dict[str, Any]:
    repo = Path(root).resolve()
    command = ["git", "-C", str(repo), "diff", "--name-only"]
    if base:
        command.append(f"{base}...HEAD")
    try:
        proc = subprocess.run(command, capture_output=True, text=True, check=False, timeout=20)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"status": "BLOCKED", "reason": str(exc), "changed_files": [], "impacts": []}
    if proc.returncode:
        return {"status": "BLOCKED", "reason": proc.stderr.strip() or "git diff unavailable", "changed_files": [], "impacts": []}
    changed = sorted({line.strip().replace("\\", "/") for line in proc.stdout.splitlines() if line.strip()})
    engineers_root = repo / "Engineers"
    owners = []
    for path in changed:
        parts = Path(path).parts
        owner = parts[1] if len(parts) > 2 and parts[0] == "Engineers" else None
        if owner and (engineers_root / owner / "ENGINEER.md").is_file():
            owners.append({"file": path, "candidate_owner": owner, "basis": "file is inside Engineer-owned folder"})
        else:
            owners.append({"file": path, "candidate_owner": None, "basis": "shared/root file; orchestrator must assign owner"})
    return {"status": "ANALYZED", "changed_files": changed, "impacts": owners,
            "note": "Git diff is read-only and may omit untracked files; inspect git status separately."}

def main() -> int:
    parser = argparse.ArgumentParser(); parser.add_argument("--root", default=str(Path(__file__).resolve().parents[3])); parser.add_argument("--base")
    args = parser.parse_args(); print(json.dumps(analyze(args.root, args.base), indent=2)); return 0
if __name__ == "__main__":
    raise SystemExit(main())
