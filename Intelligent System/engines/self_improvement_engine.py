"""Generate evidence-based self-improvement recommendations; never edits policy or code."""
from __future__ import annotations
import argparse, json
from collections import defaultdict
from pathlib import Path
from typing import Any

def analyze(history: Path) -> dict[str,Any]:
    stats=defaultdict(lambda:{"runs":0,"passes":0,"failures":0,"seconds":0.0,"tools":0})
    if not history.exists(): return {"status":"NOT_VERIFIED","recommendations":[],"reason":"No verified history file exists yet."}
    for line in history.read_text(encoding="utf-8").splitlines():
        try: e=json.loads(line)
        except json.JSONDecodeError: continue
        key=str(e.get("feature") or e.get("tool") or e.get("event") or "unknown")
        s=stats[key]; s["runs"]+=1
        if e.get("status")=="PASS": s["passes"]+=1
        elif e.get("status")=="FAIL": s["failures"]+=1
        if isinstance(e.get("duration_seconds"),(int,float)): s["seconds"]+=float(e["duration_seconds"])
        if e.get("tool"): s["tools"]+=1
    rec=[]
    for key,s in stats.items():
        if s["runs"]>=3 and s["failures"]/s["runs"]>=0.3:
            rec.append({"area":key,"recommendation":"Investigate flaky or recurring failures; add a deterministic reproduction and targeted regression test.","evidence":s})
        if s["runs"]>=5 and s["passes"]==s["runs"] and s["seconds"]/s["runs"]>60:
            rec.append({"area":key,"recommendation":"Review runtime and consider safe parallelization or test selection optimization.","evidence":s})
    return {"status":"READY","observations":dict(stats),"recommendations":rec,
            "approval_boundary":"Recommendations only. No automatic source edits, dependency upgrades, governance changes or security-policy changes."}

def main()->int:
    p=argparse.ArgumentParser(); p.add_argument("--history",type=Path,required=True); a=p.parse_args()
    result=analyze(a.history); print(json.dumps(result,indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
