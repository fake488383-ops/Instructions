"""Create an evidence report without inventing successful test results."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
from typing import Any

VALID = {"PASS", "FAIL", "PARTIAL", "BLOCKED", "NOT RUN", "NOT VERIFIED"}

def build_report(task: str, checks: list[dict[str, Any]], environment: dict[str, Any] | None = None) -> dict[str, Any]:
    normalized = []
    for item in checks:
        status = str(item.get("status", "NOT VERIFIED")).upper()
        if status not in VALID:
            raise ValueError(f"Invalid check status: {status}")
        normalized.append({"name": str(item.get("name", "unnamed check")), "status": status,
                           "evidence": item.get("evidence"), "notes": item.get("notes")})
    statuses = {x["status"] for x in normalized}
    overall = "PASS" if normalized and statuses == {"PASS"} else ("FAIL" if "FAIL" in statuses else "PARTIAL")
    if not normalized or statuses.intersection({"BLOCKED", "NOT RUN", "NOT VERIFIED", "PARTIAL"}):
        overall = "PARTIAL" if normalized else "NOT VERIFIED"
    return {"schema_version": 1, "task": task, "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "environment": environment or {}, "overall_status": overall, "checks": normalized,
            "claims_policy": "Only checks with recorded execution evidence may be marked PASS."}

def main() -> int:
    parser = argparse.ArgumentParser(); parser.add_argument("--task", required=True); parser.add_argument("--checks", required=True); parser.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        checks = json.loads(Path(args.checks).read_text(encoding="utf-8"))
        report = build_report(args.task, checks)
        out = Path(args.output); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(report, indent=2) + "\\n", encoding="utf-8")
        print(json.dumps(report, indent=2)); return 0
    except Exception as exc:
        print(f"ERROR: {exc}"); return 2
if __name__ == "__main__":
    raise SystemExit(main())
