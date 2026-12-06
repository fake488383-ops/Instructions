"""Bounded recovery planning, safety classification and failed-strategy memory.

This module never executes commands, edits project files, or dispatches agents.
The controller may automatically execute only strategies explicitly marked safe,
reversible and authorized; all other strategies remain approval-gated.
"""
from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from threading import RLock
from typing import Any

_LOCK = RLock()
_BLOCKERS = {"permission", "credential", "credentials", "authentication",
             "authorization", "quota", "rate_limit", "provider_unavailable",
             "approval_required", "destructive_approval", "billing"}
_SECRET_PATTERNS = (
    re.compile(r"(?i)\b(api[_-]?key|access[_-]?token|refresh[_-]?token|password|secret)\b\s*[:=]\s*[^\s,;]+"),
    re.compile(r"\b(sk-[A-Za-z0-9_-]{8,}|gh[pousr]_[A-Za-z0-9_]{12,})\b"),
)


def _sanitize_reason(value: str) -> str:
    cleaned = re.sub(r"\s+", " ", value).strip()
    for pattern in _SECRET_PATTERNS:
        cleaned = pattern.sub("[REDACTED]", cleaned)
    return cleaned[:500]


def task_fingerprint(task: dict[str, Any]) -> str:
    """Stable identity for equivalent task/target combinations."""
    identity = {
        "task": re.sub(r"\s+", " ", str(task.get("description") or task.get("title") or "")).strip().lower(),
        "target": str(task.get("target") or task.get("component") or "").strip().lower(),
        "acceptance": sorted(str(x).strip().lower() for x in task.get("acceptance_criteria", [])
                             if isinstance(x, str))
    }
    raw = json.dumps(identity, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


class FailureMemory:
    """Append-only JSONL memory; stores sanitized failure metadata, never full logs."""

    def __init__(self, path: str | Path):
        self.path = Path(path).expanduser().resolve()

    def records(self, fingerprint: str | None = None) -> list[dict[str, Any]]:
        if not self.path.is_file():
            return []
        result = []
        with _LOCK:
            try:
                lines = self.path.read_text(encoding="utf-8").splitlines()
            except OSError:
                return []
        for line in lines:
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(item, dict) and (fingerprint is None or item.get("task_fingerprint") == fingerprint):
                result.append(item)
        return result

    def failure_patterns(self, fingerprint: str | None = None) -> list[dict[str, Any]]:
        """Summarize recurring failure categories without changing project policy."""
        counts: dict[str, int] = {}
        for item in self.records(fingerprint):
            category = item.get("error_category", "unknown")
            if isinstance(category, str):
                counts[category] = counts.get(category, 0) + 1
        return [{"category": key, "occurrences": counts[key]}
                for key in sorted(counts) if counts[key] >= 2]

    def record_failure(self, task: dict[str, Any], strategy_id: str, reason: str,
                       *, approach: str | None = None,
                       error_category: str = "execution_failure") -> dict[str, Any]:
        if not isinstance(strategy_id, str) or not strategy_id.strip():
            raise ValueError("strategy_id is required")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("reason is required")
        item = {
            "schema_version": 1,
            "task_fingerprint": task_fingerprint(task),
            "strategy_id": strategy_id.strip(),
            "approach_fingerprint": hashlib.sha256(
                re.sub(r"\s+", " ", (approach or strategy_id).strip().lower()).encode("utf-8")
            ).hexdigest(),
            "reason": _sanitize_reason(reason),
            "error_category": re.sub(r"[^a-zA-Z0-9_.-]", "_", error_category)[:80],
            "recorded_at": datetime.now(timezone.utc).isoformat()
        }
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with _LOCK:
            with self.path.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(item, sort_keys=True) + "\n")
        return item


def plan_recovery(task: dict[str, Any], strategies: list[dict[str, Any]],
                  memory: FailureMemory, *, max_attempts: int = 3,
                  blocker: str | None = None) -> dict[str, Any]:
    """Choose the next untried, materially distinct strategy or stop safely."""
    if not isinstance(task, dict):
        raise ValueError("task must be an object")
    if max_attempts < 1 or max_attempts > 5:
        raise ValueError("max_attempts must be between 1 and 5")
    fingerprint = task_fingerprint(task)
    history = memory.records(fingerprint)
    used = {item.get("strategy_id") for item in history}
    used_approaches = {item.get("approach_fingerprint") for item in history
                       if isinstance(item.get("approach_fingerprint"), str)}
    normalized_blocker = re.sub(r"[^a-z0-9_]+", "_", (blocker or "").strip().lower()).strip("_")
    if normalized_blocker in _BLOCKERS:
        return {"status": "BLOCKED", "next_strategy": None, "attempts_used": len(history),
                "max_attempts": max_attempts, "reason": "External permission, access, quota or approval blocker; human intervention required."}
    if len(history) >= max_attempts:
        return {"status": "ESCALATE", "next_strategy": None, "attempts_used": len(history),
                "max_attempts": max_attempts, "reason": "Bounded recovery limit reached; do not repeat attempts."}

    candidates = []
    for item in strategies:
        if not isinstance(item, dict):
            continue
        sid, approach = item.get("strategy_id"), item.get("approach")
        if isinstance(sid, str) and sid.strip() and isinstance(approach, str) and approach.strip():
            candidates.append(item)
    next_item = next((item for item in candidates
                      if item["strategy_id"] not in used
                      and hashlib.sha256(
                          re.sub(r"\s+", " ", item["approach"].strip().lower()).encode("utf-8")
                      ).hexdigest() not in used_approaches), None)
    if next_item is None:
        return {"status": "ESCALATE", "next_strategy": None, "attempts_used": len(history),
                "max_attempts": max_attempts, "reason": "No unused alternative strategy remains."}
    safety_verified = all(next_item.get(key) is True
                           for key in ("safe", "reversible", "authorized"))
    return {
        "status": "READY_FOR_AUTONOMOUS_EXECUTION" if safety_verified else "READY_FOR_APPROVAL",
        "approval_required": not safety_verified,
        "automatic_execution_eligible": safety_verified,
        "next_strategy": {"strategy_id": next_item["strategy_id"],
                          "approach": next_item["approach"],
                          "rationale": next_item.get("rationale", ""),
                          "safety": {
                              "safe": next_item.get("safe") is True,
                              "reversible": next_item.get("reversible") is True,
                              "authorized": next_item.get("authorized") is True,
                          }},
        "attempts_used": len(history), "max_attempts": max_attempts,
        "failed_strategy_ids": sorted(x for x in used if isinstance(x, str)),
        "recurring_failure_patterns": memory.failure_patterns(fingerprint),
        "learning_note": ("Recurring failure categories were found; adjust the next plan and verification checks."
                          if memory.failure_patterns(fingerprint) else
                          "No repeated failure category is established yet."),
        "reason": ("All three explicit safety flags are verified; execution still requires a live controller and post-action verification."
                   if safety_verified else
                   "Safety, reversibility and authorization are not all verified; human approval is required.")
    }
