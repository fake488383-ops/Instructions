"""Dry-run-first cleanup for expired Governance Engine log artifacts.

This is a callable retention utility, not a background scheduler. The active host
must schedule it and invoke --apply only after its dry-run policy is accepted.
"""
from __future__ import annotations
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

GOVERNANCE_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = GOVERNANCE_ROOT / "Engine" / "engine_config.json"
LOG_EXTENSIONS = {".log", ".jsonl", ".ndjson", ".out", ".trace"}


def _inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except (OSError, ValueError):
        return False


def plan_cleanup(
    logs_root: str | Path,
    retention: dict[str, Any],
    now: datetime | None = None,
) -> dict[str, Any]:
    raw_root = Path(logs_root).expanduser()
    if raw_root.is_symlink():
        raise ValueError("Configured log root cannot be a symbolic link.")
    root = raw_root.resolve()
    current = now or datetime.now(timezone.utc)
    if not root.is_dir():
        raise ValueError("Configured log root must be an existing, non-symlink directory.")
    if retention.get("enabled") is not True:
        return {"status": "DISABLED", "candidates": [], "protected": [], "scanned": 0}

    days = {
        "routine": max(1, int(retention.get("routine_logs_days", 30))),
        "failure": max(1, int(retention.get("failure_logs_days", 90))),
        "critical": max(1, int(retention.get("critical_governance_security_evidence_days", 180))),
    }
    candidates = []
    protected = []
    scanned = 0
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() not in LOG_EXTENSIONS:
            continue
        if not _inside(path, root):
            continue
        scanned += 1
        name = path.name.lower()
        if retention.get("protect_active_runs", True) and ("active" in name or name.endswith(".lock")):
            protected.append({"path": str(path), "reason": "active-run protection"})
            continue
        if retention.get("protect_unresolved_incidents", True) and ("unresolved" in name or "incident" in name):
            protected.append({"path": str(path), "reason": "unresolved-incident protection"})
            continue

        category = "critical" if any(word in name for word in ("critical", "security", "audit", "governance")) else (
            "failure" if any(word in name for word in ("fail", "error", "exception")) else "routine"
        )
        age_days = max(0.0, (current.timestamp() - path.stat().st_mtime) / 86400)
        if age_days >= days[category]:
            candidates.append({
                "path": str(path),
                "category": category,
                "age_days": round(age_days, 2),
                "retention_days": days[category],
                "size_bytes": path.stat().st_size,
                "mtime_ns": path.stat().st_mtime_ns,
            })
    return {
        "status": "DRY RUN",
        "scanned": scanned,
        "candidate_count": len(candidates),
        "protected_count": len(protected),
        "candidates": candidates,
        "protected": protected,
        "deletion_performed": False,
    }


def apply_cleanup(plan: dict[str, Any], logs_root: str | Path) -> dict[str, Any]:
    raw_root = Path(logs_root).expanduser()
    if raw_root.is_symlink():
        raise ValueError("Configured log root cannot be a symbolic link.")
    root = raw_root.resolve()
    deleted = []
    errors = []
    for item in plan.get("candidates", []):
        raw_path = Path(item["path"])
        if raw_path.is_symlink():
            errors.append({"path": str(raw_path), "error": "Symbolic-link targets are never deleted."})
            continue
        path = raw_path.resolve()
        if not _inside(path, root) or not path.is_file() or path.suffix.lower() not in LOG_EXTENSIONS:
            errors.append({"path": str(path), "error": "Path changed or escaped the authorized log root."})
            continue
        try:
            if path.stat().st_size != item.get("size_bytes") or path.stat().st_mtime_ns != item.get("mtime_ns"):
                errors.append({"path": str(path), "error": "File changed after dry-run; deletion skipped."})
                continue
            path.unlink()
            deleted.append(str(path))
        except OSError as exc:
            errors.append({"path": str(path), "error": str(exc)})
    return {
        "status": "APPLIED" if not errors else "PARTIAL",
        "deleted_count": len(deleted),
        "deleted": deleted,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(DEFAULT_CONFIG))
    parser.add_argument("--apply", action="store_true", help="Delete only the candidates from the current policy scan.")
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    retention = config.get("retention", {})
    governance_root = Path(args.config).resolve().parents[1]
    allowed_scopes = retention.get("cleanup_scope", [])
    if allowed_scopes != ["Logs/"]:
        raise SystemExit("Refusing cleanup: policy scope must be exactly ['Logs/'].")
    logs_root = (governance_root / "Logs").resolve()
    if not _inside(logs_root, governance_root):
        raise SystemExit("Refusing cleanup: Logs directory escapes Governance Engine.")
    plan = plan_cleanup(logs_root, retention)
    print(json.dumps(plan, indent=2))
    if args.apply:
        result = apply_cleanup(plan, logs_root)
        print(json.dumps(result, indent=2))
        return 1 if result["errors"] else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
