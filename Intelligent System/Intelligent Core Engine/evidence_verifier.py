"""Verify evidence manifests before a QA status can be accepted.

Manifest format:
{
  "schema_version": 1,
  "task_id": "task-id",
  "commands": [{"command":"python -m pytest", "exit_code":0, "executed_at":"ISO-8601"}],
  "artifacts": [{"path":"qa-evidence/report.xml", "sha256":"<sha256>"}]
}
Artifact paths must resolve beneath --evidence-root. This tool never executes commands.
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from typing import Any

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""): h.update(chunk)
    return h.hexdigest()

def verify(manifest_path: Path, evidence_root: Path) -> dict[str, Any]:
    try: data=json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc: return {"status":"NOT_VERIFIED","reason":f"Manifest unreadable: {exc}","verified_artifacts":[]}
    if not isinstance(data,dict) or data.get("schema_version") != 1:
        return {"status":"NOT_VERIFIED","reason":"Unsupported or invalid manifest schema","verified_artifacts":[]}
    commands=data.get("commands")
    artifacts=data.get("artifacts")
    if not isinstance(commands,list) or not commands:
        return {"status":"NOT_VERIFIED","reason":"No executed command records supplied","verified_artifacts":[]}
    failures=[]
    for item in commands:
        if not isinstance(item,dict) or not isinstance(item.get("exit_code"),int):
            failures.append("Command record missing integer exit_code")
        elif item["exit_code"] != 0:
            failures.append(f"Command failed (exit {item['exit_code']}): {item.get('command','unknown')}")
    root=evidence_root.resolve()
    verified=[]
    for item in artifacts if isinstance(artifacts,list) else []:
        try:
            candidate=(root/str(item["path"])).resolve()
            candidate.relative_to(root)
            if not candidate.is_file(): raise FileNotFoundError(candidate)
            expected=str(item["sha256"]).lower()
            actual=sha256(candidate)
            if actual != expected: raise ValueError(f"SHA-256 mismatch: {item['path']}")
            verified.append({"path":str(candidate),"sha256":actual})
        except Exception as exc: failures.append(f"Artifact verification failed: {exc}")
    if failures: status="FAIL"
    elif not verified: status="NOT_VERIFIED"
    else: status="PASS"
    return {"status":status,"task_id":data.get("task_id"),"command_count":len(commands),
            "verified_artifacts":verified,"failures":failures,
            "note":"A PASS here verifies manifest integrity and recorded exit codes; it does not independently prove test quality."}

def main() -> int:
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",required=True,type=Path)
    p.add_argument("--evidence-root",required=True,type=Path)
    a=p.parse_args(); result=verify(a.manifest,a.evidence_root)
    print(json.dumps(result,indent=2))
    return 0 if result["status"]=="PASS" else 2
if __name__=="__main__": raise SystemExit(main())
