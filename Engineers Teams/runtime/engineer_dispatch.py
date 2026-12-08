"""Dispatch bounded Engineer tasks through the verified host adapter.

Selection stays in ``role_selector.py`` and the active AI Agent keeps the final
scope decision. This module builds each Engineer's task from its charter and
capability profile, dispatches one independent host session per role, waits for
provider-confirmed completion, retrieves the exact session output and returns
evidence records suitable for the MCP task ledger.

It never fabricates a session, never marks a read-only readiness check as
development work, and never records PASS without retrieved evidence.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

try:
    from host_adapter import load_adapter
except ModuleNotFoundError:  # imported as runtime.engineer_dispatch
    from .host_adapter import load_adapter

MAX_CONTEXT_FILE_CHARS = 40000


def build_engineer_task(engineers_root: Path, engineer: str, task: dict[str, Any]) -> dict[str, Any]:
    """Build one Engineer's provider task with its complete charter and profile."""
    folder = Path(engineers_root) / engineer
    charter_path = folder / "ENGINEER.md"
    profile_path = folder / "CAPABILITY_PROFILE.json"
    if not charter_path.is_file() or not profile_path.is_file():
        raise FileNotFoundError(f"Missing charter or capability profile for {engineer}")

    project_root = Path(task.get("project_root") or ".").resolve()
    context_parts: list[str] = []
    if str(task.get("context") or "").strip():
        context_parts.append(str(task["context"]).strip())
    for raw in task.get("context_files") or []:
        path = Path(raw)
        if not path.is_absolute():
            path = project_root / raw
        path = path.resolve()
        if not path.is_file():
            raise FileNotFoundError(f"Context file not found: {path}")
        content = path.read_text(encoding="utf-8", errors="replace")[:MAX_CONTEXT_FILE_CHARS]
        context_parts.append(f"### {raw}\n```\n{content}\n```")

    return {
        "kind": "engineer_development_task",
        "engineer": engineer,
        "title": task.get("title") or "Engineer domain task",
        "instructions": task.get("instructions") or "",
        "acceptance_criteria": task.get("acceptance_criteria") or [],
        "context": "\n\n".join(part for part in context_parts if part),
        "charter_path": str(charter_path),
        "profile_path": str(profile_path),
        "charter_content": charter_path.read_text(encoding="utf-8"),
        "profile_content": profile_path.read_text(encoding="utf-8"),
    }


def dispatch_engineer(
    adapter: Any,
    engineers_root: Path,
    engineer: str,
    task: dict[str, Any],
    *,
    timeout_seconds: int = 300,
) -> dict[str, Any]:
    """Run one Engineer in one independent provider session and collect its evidence."""
    payload = build_engineer_task(engineers_root, engineer, task)
    started = time.time()
    try:
        dispatched = adapter.dispatch(payload, engineer=engineer)
    except Exception as exc:  # provider failure must stay BLOCKED, never PASS
        return {"engineer": engineer, "status": "BLOCKED",
                "reason": f"Dispatch failed: {type(exc).__name__}: {exc}"}
    session_id = str((dispatched or {}).get("session_id") or "")
    if not session_id:
        return {"engineer": engineer, "status": "BLOCKED", "reason": "Dispatch returned no provider session id."}
    if dispatched.get("simulated") is True or dispatched.get("dry_run") is True:
        return {"engineer": engineer, "session_id": session_id, "status": "BLOCKED",
                "reason": "Simulated/dry-run dispatch is not valid evidence."}
    try:
        waited = adapter.wait(session_id, timeout_seconds=timeout_seconds)
    except Exception as exc:
        return {"engineer": engineer, "session_id": session_id, "status": "BLOCKED",
                "reason": f"Wait failed: {type(exc).__name__}: {exc}"}
    if not waited.get("completed"):
        return {"engineer": engineer, "session_id": session_id, "status": "BLOCKED",
                "reason": waited.get("reason") or "Session did not reach a verified completed state."}
    try:
        output = adapter.get_output(session_id)
    except Exception as exc:
        return {"engineer": engineer, "session_id": session_id, "status": "BLOCKED",
                "reason": f"Output retrieval failed: {type(exc).__name__}: {exc}"}
    if not isinstance(output, dict):
        return {"engineer": engineer, "session_id": session_id, "status": "BLOCKED",
                "reason": "Session output is not a structured object."}
    passed = (
        output.get("status") == "PASS"
        and output.get("engineer_name") == engineer
        and output.get("domain_understood") is True
        and bool(str(output.get("evidence") or "").strip())
    )
    return {
        "engineer": engineer,
        "session_id": session_id,
        "status": "PASS" if passed else "FAIL",
        "duration_seconds": round(time.time() - started, 2),
        "output": output,
        "reason": None if passed else "Output failed Engineer identity, status or evidence validation.",
    }


def dispatch_task(
    engineers_root: Path,
    task: dict[str, Any],
    *,
    engineers: list[str] | None = None,
    timeout_seconds: int = 300,
    adapter: Any = None,
) -> dict[str, Any]:
    """Dispatch the selected Engineers serially and return a fail-closed summary."""
    engineers_root = Path(engineers_root)
    if adapter is None:
        loaded = load_adapter({
            "engineers_root": str(engineers_root),
            "project_root": str(task.get("project_root") or "."),
        })
        if loaded.adapter is None:
            return {"status": "BLOCKED", "reason": loaded.reason, "passed": 0, "total": 0, "results": []}
        adapter = loaded.adapter
    names = engineers or list(task.get("engineers") or [])
    if not names:
        return {"status": "BLOCKED", "reason": "No Engineers selected.", "passed": 0, "total": 0, "results": []}
    results = [
        dispatch_engineer(adapter, engineers_root, name, task, timeout_seconds=timeout_seconds)
        for name in names
    ]
    passed = sum(item["status"] == "PASS" for item in results)
    status = "PASS" if passed == len(results) else ("PARTIAL" if passed else "BLOCKED")
    return {"status": status, "passed": passed, "total": len(results), "results": results}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, help="JSON task spec with title, instructions, engineers and context.")
    parser.add_argument("--engineers-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--output", help="Optional JSON evidence output path.")
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    result = dispatch_task(Path(args.engineers_root), spec, timeout_seconds=args.timeout)
    rendered = json.dumps(result, indent=2)
    print(rendered)
    if args.output:
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rendered + "\n", encoding="utf-8")
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
