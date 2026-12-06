"""Explicit defect lifecycle state machine owned by QA Testing Engineer.

This records transitions; it does not autonomously modify source code or approve
a fix. A domain owner performs the fix and QA independently retests it.
"""
from __future__ import annotations
import argparse, json, os, sys, tempfile, time, uuid
from pathlib import Path
from typing import Any

ENGINEERS_ROOT = Path(__file__).resolve().parents[1]
if str(ENGINEERS_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINEERS_ROOT))
from defect_route import route_defect

TRANSITIONS = {
 "NEW": {"TRIAGED_PENDING_OWNER_ACCEPTANCE"},
 "TRIAGED_PENDING_OWNER_ACCEPTANCE": {"ASSIGNED"},
 "ASSIGNED": {"IN_PROGRESS"},
 "IN_PROGRESS": {"FIX_SUBMITTED"},
 "FIX_SUBMITTED": {"QA_RETEST"},
 "QA_RETEST": {"CLOSED", "REOPENED", "BLOCKED"},
 "REOPENED": {"ASSIGNED"},
 "BLOCKED": {"ASSIGNED"},
 "CLOSED": set()
}

def create_defect(payload: dict[str, Any]) -> dict[str, Any]:
    if not str(payload.get("title", "")).strip() or not str(payload.get("description", "")).strip():
        raise ValueError("Defect title and description are required")
    defect = dict(payload)
    defect.setdefault("id", "DEF-" + uuid.uuid4().hex[:10].upper())
    defect["status"] = "NEW"
    defect["routing"] = route_defect(defect, ENGINEERS_ROOT)
    defect["history"] = []
    return transition_defect(defect, "TRIAGED_PENDING_OWNER_ACCEPTANCE", actor="QA Testing Engineer",
                             note="Initial triage; candidate owner requires orchestrator/owner confirmation.")

def transition_defect(defect: dict[str, Any], new_status: str, actor: str,
                      note: str = "", evidence: str | None = None,
                      retest_result: str | None = None, owner: str | None = None) -> dict[str, Any]:
    current = str(defect.get("status", "NEW"))
    if new_status not in TRANSITIONS.get(current, set()):
        raise ValueError(f"Invalid defect transition: {current} -> {new_status}")
    if new_status == "ASSIGNED" and not (owner or defect.get("owner")):
        raise ValueError("An accountable domain Engineer must be named before ASSIGNED")
    if new_status == "CLOSED" and retest_result != "PASS":
        raise ValueError("Only an independent QA retest with PASS may close a defect")
    if new_status == "REOPENED" and retest_result != "FAIL":
        raise ValueError("REOPENED requires an independent QA retest with FAIL")
    if new_status == "BLOCKED" and retest_result != "BLOCKED":
        raise ValueError("BLOCKED requires a documented blocked QA retest")
    updated = dict(defect)
    if owner:
        updated["owner"] = owner
    updated["status"] = new_status
    event = {"from": current, "to": new_status, "actor": actor,
             "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "note": note, "evidence": evidence, "retest_result": retest_result}
    updated["history"] = list(defect.get("history", [])) + [event]
    return updated

def save_state(path: str | Path, defect: dict[str, Any]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=target.name + ".", suffix=".tmp", dir=str(target.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(defect, stream, indent=2); stream.write("\n")
        os.replace(temp_name, target)
    except Exception:
        try: os.unlink(temp_name)
        except OSError: pass
        raise

def main() -> int:
    parser = argparse.ArgumentParser(description="QA-owned defect lifecycle tracker")
    sub = parser.add_subparsers(dest="action", required=True)
    new = sub.add_parser("create"); new.add_argument("input"); new.add_argument("--state-file", required=True)
    step = sub.add_parser("transition"); step.add_argument("state_file"); step.add_argument("new_status")
    step.add_argument("--actor", required=True); step.add_argument("--owner"); step.add_argument("--note", default="")
    step.add_argument("--evidence"); step.add_argument("--retest-result", choices=["PASS", "FAIL", "BLOCKED"])
    args = parser.parse_args()
    try:
        if args.action == "create":
            defect = create_defect(json.loads(Path(args.input).read_text(encoding="utf-8")))
            save_state(args.state_file, defect)
        else:
            defect = json.loads(Path(args.state_file).read_text(encoding="utf-8"))
            defect = transition_defect(defect, args.new_status, args.actor, args.note, args.evidence, args.retest_result, args.owner)
            save_state(args.state_file, defect)
        print(json.dumps(defect, indent=2)); return 0
    except Exception as exc:
        print(f"ERROR: {exc}"); return 2

if __name__ == "__main__":
    raise SystemExit(main())
