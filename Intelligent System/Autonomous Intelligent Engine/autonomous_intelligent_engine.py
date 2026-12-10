"""Unified autonomous execution and self-optimization entry point.

This module discovers and prioritizes project issues. The connected MCP AI Agent
executes approved in-scope changes and the QA roles independently verify them.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from self_optimization_engine import audit_project
from project_impact_analyzer import analyze as analyze_impact


def analyze_and_plan(project_root: Path, changed_files: list[str] | None = None) -> dict[str, Any]:
    root = project_root.expanduser().resolve()
    audit = audit_project(root)
    impact = analyze_impact(root, changed_files)
    findings = audit.get("findings", [])
    priorities = {"HIGH": 3, "MEDIUM": 2, "LOW": 1, "INFO": 0}
    findings = sorted(findings, key=lambda item: priorities.get(item.get("severity"), 0), reverse=True)
    return {
        "status": "ANALYSIS_COMPLETE",
        "engine": "Autonomous Intelligent Engine",
        "project_root": str(root),
        "autonomous_execution_required": True,
        "audit": audit,
        "impact": impact,
        "prioritized_findings": findings,
        "next_actions": [
            "Inspect findings and project context; discover any additional technology-specific checks.",
            "Implement every high-value safe in-scope improvement through the connected AI Agent.",
            "Run focused checks and risk-based regression; coordinate Automation QA then Manual QA.",
            "Repair failures with distinct safe strategies, re-audit, and record before/after evidence.",
            "Continue until evidence-backed PASS or a genuine external/approval blocker."
        ],
        "limitations": [
            "This entry point analyzes and plans; the connected MCP AI Agent must execute edits and commands.",
            "No runtime, test, security or performance PASS is inferred from static analysis."
        ]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--changed", nargs="*")
    args = parser.parse_args()
    result = analyze_and_plan(args.project_root, args.changed or None)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
