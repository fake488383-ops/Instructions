"""QA tool lifecycle intelligence.

This module records real usage and creates conservative lifecycle recommendations.
It does not install/uninstall packages or delete artifacts. Those actions require
verified package-manager and retention adapters in the local runtime.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "qa_tool_inventory.json"
AUDIT = ROOT / "tool_lifecycle_audit.jsonl"
DEFAULT_INACTIVE_DAYS = 45


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_registry() -> dict[str, Any]:
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if data.get("owner") != "QA Automation Engineer":
        raise ValueError("Inventory owner mismatch.")
    tools = data.get("tools")
    if not isinstance(tools, list) or len(tools) > int(data.get("max_managed_tools", 500)):
        raise ValueError("Invalid tool inventory or configured ceiling exceeded.")
    return data


def save_registry(data: dict[str, Any]) -> None:
    data["count"] = len(data["tools"])
    tmp = REGISTRY.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    tmp.replace(REGISTRY)


def audit(event: dict[str, Any]) -> None:
    event = {"timestamp": utc_now(), **event}
    with AUDIT.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, sort_keys=True) + "\n")


def find_tool(data: dict[str, Any], ecosystem: str, package_name: str) -> dict[str, Any]:
    for item in data["tools"]:
        if item.get("ecosystem") == ecosystem and item.get("package_name") == package_name:
            return item
    raise ValueError(f"Tool is not registered: {ecosystem}/{package_name}")


def record_use(args: argparse.Namespace) -> int:
    data = load_registry()
    item = find_tool(data, args.ecosystem, args.package_name)
    item["last_used"] = utc_now()
    item["usage_count"] = int(item.get("usage_count", 0)) + 1
    if args.task_id:
        tasks = item.setdefault("used_by_tasks", [])
        if args.task_id not in tasks:
            tasks.append(args.task_id)
    if args.test_id:
        tests = item.setdefault("dependent_tests", [])
        if args.test_id not in tests:
            tests.append(args.test_id)
    save_registry(data)
    audit({"event": "tool_used", "ecosystem": args.ecosystem,
           "package_name": args.package_name, "task_id": args.task_id,
           "test_id": args.test_id, "usage_count": item["usage_count"]})
    print("Recorded verified tool usage.")
    return 0


def lifecycle_class(item: dict[str, Any]) -> str:
    if item.get("pinned") or item.get("core") or item.get("active"):
        return "CORE" if item.get("core") or item.get("pinned") else "PROTECTED"
    return item.get("lifecycle_class", "ADAPTIVE")


def cleanup_plan(data: dict[str, Any], inactive_days: int) -> dict[str, Any]:
    cutoff = datetime.now(timezone.utc) - timedelta(days=inactive_days)
    candidates, protected = [], []
    for item in data["tools"]:
        reason = []
        category = lifecycle_class(item)
        if category in ("CORE", "PROTECTED"):
            reason.append("core/pinned/active protection")
        if item.get("owner") != "QA Automation Engineer":
            reason.append("not QA-owned")
        if item.get("dependent_tests"):
            reason.append("dependent tests are registered")
        if item.get("used_by_tasks"):
            reason.append("task usage history exists; review task closure/dependencies")
        last_used = item.get("last_used")
        if not last_used:
            reason.append("missing last-used timestamp; cannot prove inactivity")
        else:
            try:
                stamp = datetime.fromisoformat(last_used.replace("Z", "+00:00"))
                if stamp.tzinfo is None:
                    stamp = stamp.replace(tzinfo=timezone.utc)
                if stamp > cutoff:
                    reason.append(f"used within {inactive_days} days")
            except ValueError:
                reason.append("invalid last-used timestamp")
        if reason:
            protected.append({"package": f'{item.get("ecosystem")}/{item.get("package_name")}',
                              "status": "SKIP_REVIEW_REQUIRED", "reasons": reason})
        else:
            candidates.append({"package": f'{item.get("ecosystem")}/{item.get("package_name")}',
                               "status": "CANDIDATE_ONLY",
                               "reason": f"no recorded use for at least {inactive_days} days; verify package-manager and dependency graph"})
    return {"generated_at": utc_now(), "mode": "DRY_RUN_ONLY",
            "inactive_days": inactive_days, "cleanup_candidates": candidates,
            "skipped_or_protected": protected,
            "warning": "No package is uninstalled by this module. A separate verified adapter and final safety gate are required."}


def main() -> int:
    parser = argparse.ArgumentParser(description="QA tool lifecycle usage and dry-run cleanup intelligence.")
    sub = parser.add_subparsers(dest="command", required=True)
    use = sub.add_parser("record-use")
    use.add_argument("--ecosystem", required=True)
    use.add_argument("--package-name", required=True)
    use.add_argument("--task-id")
    use.add_argument("--test-id")
    plan = sub.add_parser("plan-cleanup")
    plan.add_argument("--inactive-days", type=int, default=DEFAULT_INACTIVE_DAYS)
    args = parser.parse_args()
    if args.command == "record-use":
        return record_use(args)
    if args.inactive_days < 1:
        raise ValueError("inactive-days must be at least 1")
    result = cleanup_plan(load_registry(), args.inactive_days)
    audit({"event": "cleanup_plan_generated", "candidate_count": len(result["cleanup_candidates"]),
           "skipped_count": len(result["skipped_or_protected"]), "mode": "DRY_RUN_ONLY"})
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        raise SystemExit(f"ERROR: {exc}")
