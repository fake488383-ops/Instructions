"""Crash-recovery and quota-aware resume controller for Governed tasks.

Reads the shared MCP task ledger and the persisted provider quota state. It is
safe to call on every startup: it reports pending Engineer handoffs, open
defects and unsatisfied gates, and it refuses to suggest dispatch before a
provider Retry-After window has elapsed.

It never mutates the ledger and never claims a PASS. The active AI Agent (or a
scheduled host automation) uses this report to resume the same task without
duplicating completed sessions.

CLI (from Intelligent System/Engineers Teams):

    python -m runtime.pending_resume --status
    python -m runtime.pending_resume --status --now-ms 1796688984007

Exit codes: 0 = resume allowed or nothing pending, 3 = pending work still
blocked by the provider quota window.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any


def load_quota_state(engineers_root: Path) -> dict[str, Any]:
    path = Path(engineers_root) / ".runtime" / "quota_state.json"
    if not path.is_file():
        return {"blocked": False}
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"blocked": False}
    return state if isinstance(state, dict) else {"blocked": False}


def resume_allowed(engineers_root: Path, now_ms: int | None = None) -> dict[str, Any]:
    state = load_quota_state(engineers_root)
    retry_at = int(state.get("retry_at_epoch_ms") or 0)
    now = int(time.time() * 1000) if now_ms is None else int(now_ms)
    blocked = bool(state.get("blocked")) and now < retry_at
    return {
        "allowed": not blocked,
        "blocked": blocked,
        "retry_at_epoch_ms": retry_at,
        "remaining_seconds": max(0, (retry_at - now) // 1000) if blocked else 0,
        "reason": (
            f"Provider rate limit until epoch {retry_at} ms"
            if blocked else "No active provider rate limit."
        ),
    }


def pending_work(ledger_path: Path) -> list[dict[str, Any]]:
    ledger_path = Path(ledger_path)
    if not ledger_path.is_file():
        return []
    try:
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    if not isinstance(ledger, dict):
        return []
    pending = []
    for task_id, task in (ledger.get("tasks") or {}).items():
        if not isinstance(task, dict) or task.get("status") == "COMPLETE":
            continue
        handoffs = task.get("engineer_handoffs") or {}
        outstanding = [
            name for name in task.get("selected_engineers") or []
            if (handoffs.get(name) or {}).get("status") != "PASS"
        ]
        open_defects = [
            item.get("defect_id") for item in task.get("defects") or []
            if str(item.get("status", "OPEN")).upper() != "RESOLVED"
        ]
        missing_gates = [
            gate for gate, required in (task.get("required_gates") or {}).items()
            if required and (task.get("verifications") or {}).get(gate, {}).get("status") not in ("PASS", "NOT APPLICABLE")
        ]
        pending.append({
            "task_id": task_id,
            "title": task.get("title"),
            "status": task.get("status"),
            "outstanding_handoffs": outstanding,
            "open_defects": open_defects,
            "missing_gates": missing_gates,
        })
    return pending


def recovery_report(engineers_root: Path, ledger_path: Path, now_ms: int | None = None) -> dict[str, Any]:
    quota = resume_allowed(engineers_root, now_ms=now_ms)
    tasks = pending_work(ledger_path)
    ready = quota["allowed"] and bool(tasks)
    return {
        "schema_version": 1,
        "quota": quota,
        "pending_tasks": tasks,
        "resume_ready": ready,
        "next_action": (
            "Resume the pending handoffs, defect retests and gates in the same task."
            if ready else
            "Wait for the provider retry window; do not dispatch duplicate sessions."
            if tasks else
            "No pending work."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engineers-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--ledger", help="Task ledger path; defaults to the shared MCP ledger.")
    parser.add_argument("--now-ms", type=int, help="Override the current epoch milliseconds (diagnostics).")
    parser.add_argument("--status", action="store_true", help="Print the recovery report (default).")
    args = parser.parse_args()
    engineers_root = Path(args.engineers_root).resolve()
    ledger = Path(args.ledger) if args.ledger else engineers_root.parent / "MCP Server" / ".runtime" / "task_ledger.json"
    report = recovery_report(engineers_root, ledger, now_ms=args.now_ms)
    print(json.dumps(report, indent=2))
    if report["pending_tasks"] and not report["quota"]["allowed"]:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
