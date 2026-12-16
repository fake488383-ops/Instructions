"""Intelligent Engine CLI entry point for readiness and evidence evaluation."""
from __future__ import annotations

import argparse
import json

from workflow import prepare_workflow, evaluate_task_workflow, evaluate_readiness_workflow


def main() -> int:
    parser = argparse.ArgumentParser(description="Intelligent Engine readiness and task workflow")
    parser.add_argument("prompt", nargs="?", help="Development task or Follow AGENTS.md readiness request")
    parser.add_argument("--task-status", dest="task_id", help="Evaluate stored MCP evidence for an existing task")
    parser.add_argument("--readiness-status", action="store_true", help="Evaluate readiness evidence and return the next automatic checks")
    args = parser.parse_args()

    if args.readiness_status:
        result = evaluate_readiness_workflow()
    elif args.task_id:
        result = evaluate_task_workflow(args.task_id)
    elif args.prompt:
        result = prepare_workflow(args.prompt)
    else:
        parser.error("Provide a prompt or --task-status TASK_ID.")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
