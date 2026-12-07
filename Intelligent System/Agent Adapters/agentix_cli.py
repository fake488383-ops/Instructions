"""CLI interface to the shared Intelligent System core.

This is an alternate client interface, not a second server or independent state store.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ADAPTERS_DIR = Path(__file__).resolve().parent
MCP_SERVER_DIR = ADAPTERS_DIR.parent / "MCP Server"
if str(MCP_SERVER_DIR) not in sys.path:
    sys.path.insert(0, str(MCP_SERVER_DIR))

import server


def _render(result: dict[str, Any]) -> int:
    print(json.dumps(result, indent=2, ensure_ascii=False))
    status = str(result.get("status", "")).upper()
    return 1 if status in {"FAIL", "BLOCKED"} else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status", help="Verify local framework package")
    sub.add_parser("engineers", help="List canonical Engineer profiles")
    sub.add_parser("capabilities", help="Show framework and MCP client capabilities")

    plan = sub.add_parser("plan", help="Create a development plan")
    plan.add_argument("--description", required=True)
    plan.add_argument("--requires-build", action="store_true")
    plan.add_argument("--requires-runtime", action="store_true")

    prepare = sub.add_parser("prepare", help="Plan and create a shared task record")
    prepare.add_argument("--title", required=True)
    prepare.add_argument("--description", required=True)
    prepare.add_argument("--requires-build", action="store_true")
    prepare.add_argument("--requires-runtime", action="store_true")
    prepare.add_argument("--native-subagents-verified", action="store_true")

    quality = sub.add_parser("quality-plan", help="Create a verification plan")
    quality.add_argument("--requires-build", action="store_true")
    quality.add_argument("--requires-runtime", action="store_true")
    quality.add_argument("--change-kind", default="software")

    add = sub.add_parser("knowledge-add", help="Store a verified project fact")
    add.add_argument("--category", required=True)
    add.add_argument("--fact", required=True)
    add.add_argument("--evidence", required=True)

    search = sub.add_parser("knowledge-search", help="Search durable project knowledge")
    search.add_argument("--query", required=True)
    search.add_argument("--limit", type=int, default=5)

    task = sub.add_parser("task-status", help="Read a shared task record")
    task.add_argument("--task-id", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "status":
        result = server.framework_status()
    elif args.command == "engineers":
        result = server.list_engineers()
    elif args.command == "capabilities":
        result = server.framework_capabilities()
    elif args.command == "plan":
        result = server.plan_development(args.description, args.requires_build, args.requires_runtime)
    elif args.command == "prepare":
        result = server.prepare_development_task(
            args.title, args.description, args.requires_build, args.requires_runtime,
            args.native_subagents_verified,
        )
    elif args.command == "quality-plan":
        result = server.get_quality_plan(args.requires_build, args.requires_runtime, args.change_kind)
    elif args.command == "knowledge-add":
        result = server.remember_project_knowledge(args.category, args.fact, args.evidence)
    elif args.command == "knowledge-search":
        result = server.search_project_knowledge(args.query, args.limit)
    elif args.command == "task-status":
        result = server.get_task_status(args.task_id)
    else:
        return 2
    return _render(result)


if __name__ == "__main__":
    raise SystemExit(main())
