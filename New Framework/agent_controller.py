"""CLI coordinator for runtime checks, task state, verification, and reports."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

FRAMEWORK_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(FRAMEWORK_DIR))

from agent_runtime.runtime_manager import RuntimeManager
from development.development_engine import DevelopmentEngine
from reports.report_manager import ReportManager
from testing.test_manager import TestManager


def main() -> int:
    parser = argparse.ArgumentParser(description="New Framework task and verification controller")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="Validate runtime and configuration")
    start = sub.add_parser("start", help="Create a tracked task")
    start.add_argument("--task", required=True, help="Task description")
    verify = sub.add_parser("verify", help="Run framework and project tests")
    verify.add_argument("--task-id", required=True)
    finish = sub.add_parser("finish", help="Complete a task only after PASS verification")
    finish.add_argument("--task-id", required=True)
    note = sub.add_parser("note", help="Add an evidence/work note to a task")
    note.add_argument("--task-id", required=True)
    note.add_argument("--text", required=True)
    report = sub.add_parser("report", help="Generate Markdown and JSON task reports")
    report.add_argument("--task-id", required=True)
    args = parser.parse_args()

    runtime = RuntimeManager(FRAMEWORK_DIR)
    try:
        config = runtime.load_config()
        state_dir = FRAMEWORK_DIR / config.get("state_dir", ".runtime")
        engine = DevelopmentEngine(state_dir)

        if args.command == "check":
            result = runtime.check()
            print(json.dumps(result, indent=2))
            return 0 if result["status"] == "READY" else 2

        if args.command == "start":
            result = engine.start_task(args.task)
            print(json.dumps(result, indent=2))
            return 0

        if args.command == "note":
            result = engine.add_note(args.task_id, args.text)
            print(json.dumps(result, indent=2))
            return 0

        if args.command == "verify":
            result = TestManager(FRAMEWORK_DIR, runtime.project_root, config).verify()
            engine.record_verification(args.task_id, result)
            print(json.dumps(result, indent=2))
            return 0 if result["status"] == "PASS" else 3

        if args.command == "finish":
            result = engine.finish_task(args.task_id)
            print(json.dumps(result, indent=2))
            return 0

        if args.command == "report":
            task = engine.get_task(args.task_id)
            result = ReportManager(FRAMEWORK_DIR / config.get("reports_dir", "Reports")).generate(task)
            print(json.dumps(result, indent=2))
            return 0

    except (OSError, ValueError, KeyError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
