"""Command-line interface for Geospatial Systems Engineer."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .engine import assess_task, verify_evidence


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Geospatial Systems Engineer domain assessment")
    parser.add_argument("task", nargs="?", help="Task description; stdin is used when omitted")
    parser.add_argument("--file", action="append", default=[], help="Changed file path (repeatable)")
    parser.add_argument("--verify", help="JSON file containing evidence-name:boolean pairs")
    args = parser.parse_args(argv)
    if args.verify:
        try:
            result = verify_evidence(json.loads(Path(args.verify).read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError, TypeError) as exc:
            parser.error(f"cannot read evidence JSON: {exc}")
    else:
        task = args.task if args.task is not None else sys.stdin.read()
        try:
            result = assess_task(task, args.file).to_dict()
        except ValueError as exc:
            parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 0 if result.get("status") in ("PASS", "NO_DOMAIN_MATCH") else 2

if __name__ == "__main__":
    raise SystemExit(main())
