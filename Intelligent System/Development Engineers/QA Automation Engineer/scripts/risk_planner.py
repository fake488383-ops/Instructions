"""Conservative, explainable risk prompts based on task text and changed paths."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from typing import Any

RULES = {
 "security": (("auth","token","secret","permission","security","crypto"), "Security Engineer"),
 "privacy": (("personal data","privacy","consent","retention"), "Privacy Engineer"),
 "database": (("database","migration","schema","sql"), "Database Engineer"),
 "runtime": ((".cpp",".hpp",".exe","cmake","qt","webengine"), "Build Toolchain Engineer"),
 "frontend": ((".html",".css",".js","frontend","ui"), "Frontend Engineer"),
 "performance": (("performance","latency","memory","cpu"), "Performance Engineer"),
 "reliability": (("retry","timeout","crash","recovery","reliability"), "Reliability Engineer"),
 "release": (("release","installer","version","package"), "Release Engineer")
}

def assess(task: str, changed_paths: list[str] | None = None) -> dict[str, Any]:
    text = (task + " " + " ".join(changed_paths or [])).lower()
    risks = []
    for category, (terms, owner) in RULES.items():
        hits = [term for term in terms if term in text]
        if hits:
            risks.append({"category": category, "candidate_owner": owner, "matched_signals": hits,
                          "recommended_checks": ["derive domain-specific checks", "review failure and regression paths"]})
    return {"status": "RISK_CANDIDATES", "risk_count": len(risks), "risks": risks,
            "review_required": True, "note": "Heuristic prompts only; absence of a signal does not prove absence of risk."}

def main() -> int:
    parser = argparse.ArgumentParser(); parser.add_argument("task"); parser.add_argument("--changed", nargs="*", default=[])
    args = parser.parse_args(); print(json.dumps(assess(args.task, args.changed), indent=2)); return 0
if __name__ == "__main__":
    raise SystemExit(main())
