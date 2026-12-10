"""Read-only Intelligent System health checks; no automatic process termination/restart."""
from __future__ import annotations
import argparse, json, shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

def check(state_file:Path, tools_roots:list[Path], evidence_root:Path, stale_hours:int=24)->dict[str,Any]:
    checks=[]
    if state_file.exists():
        try:
            state=json.loads(state_file.read_text(encoding="utf-8"))
            phase=state.get("phase","unknown")
            updated=state.get("updated_at") or state.get("created_at")
            stale=False
            if updated:
                stamp=datetime.fromisoformat(updated.replace("Z","+00:00"))
                stale=(datetime.now(timezone.utc)-stamp.astimezone(timezone.utc)).total_seconds()>stale_hours*3600
            checks.append({"name":"mcp_state_integrity","status":"PASS","phase":phase,"stale":stale,
                           "note":"Stale task is reported for review; never auto-closed."})
        except Exception as exc: checks.append({"name":"mcp_state_integrity","status":"FAIL","error":str(exc)})
    else: checks.append({"name":"mcp_state_integrity","status":"PASS","note":"No active state file; idle state."})
    for root in tools_roots:
        checks.append({"name":"tool_directory","path":str(root),"status":"PASS" if root.exists() else "NOT_VERIFIED"})
    evidence_root.mkdir(parents=True,exist_ok=True)
    try:
        usage=shutil.disk_usage(evidence_root)
        checks.append({"name":"evidence_storage","status":"PASS" if usage.free>512*1024*1024 else "WARNING",
                       "free_bytes":usage.free})
    except OSError as exc: checks.append({"name":"evidence_storage","status":"FAIL","error":str(exc)})
    overall="FAIL" if any(x["status"]=="FAIL" for x in checks) else ("NOT_VERIFIED" if any(x["status"]=="NOT_VERIFIED" for x in checks) else "PASS")
    return {"status":overall,"checked_at":datetime.now(timezone.utc).isoformat(),"checks":checks,
            "policy":"Read-only health report. Never kill user processes, restart services, delete data or change security settings automatically."}

def main()->int:
    p=argparse.ArgumentParser(); p.add_argument("--state",type=Path,default=Path("../.intelligent_system_state.json"))
    p.add_argument("--evidence-root",type=Path,default=Path("../qa-evidence")); p.add_argument("--tools-root",type=Path,nargs="*",default=[])
    a=p.parse_args(); r=check(a.state,a.tools_root,a.evidence_root); print(json.dumps(r,indent=2))
    return 0 if r["status"]=="PASS" else 2
if __name__=="__main__": raise SystemExit(main())
