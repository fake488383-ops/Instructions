"""Lightweight changed-file impact analysis for selecting regression tests."""
from __future__ import annotations
import argparse, json, re, subprocess
from pathlib import Path
from typing import Any

TEXT_EXT={".py",".cpp",".c",".h",".hpp",".js",".jsx",".ts",".tsx",".cmake",".txt",".json"}
TEST_HINTS=("test","spec","tests","qa")

def changed_files(root: Path) -> list[str]:
    try:
        r=subprocess.run(["git","diff","HEAD","--name-only"],cwd=root,text=True,capture_output=True,check=True)
        names=[x.strip().replace("\\","/") for x in r.stdout.splitlines() if x.strip()]
        if names: return names
        r=subprocess.run(["git","diff","--cached","--name-only"],cwd=root,text=True,capture_output=True,check=True)
        return [x.strip().replace("\\","/") for x in r.stdout.splitlines() if x.strip()]
    except Exception: return []

def analyze(root: Path, changed: list[str] | None=None) -> dict[str,Any]:
    root=root.resolve(); changed=changed if changed is not None else changed_files(root)
    if not changed:
        return {"status":"NOT_VERIFIED","changed_files":[],"affected_files":[],"recommended_tests":["full_regression"],"impact_unknown":True,"reason":"No Git diff could be established."}
    needles={Path(x).stem.lower() for x in changed}
    affected=set(changed); test_files=set()
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in TEXT_EXT: continue
        if any(part in {".git","Builds","node_modules",".venv","venv","Tools"} for part in p.parts): continue
        try:
            if p.stat().st_size>1_000_000: continue
            text=p.read_text(encoding="utf-8",errors="ignore")
        except OSError: continue
        rel=p.relative_to(root).as_posix()
        if p.stem.lower().startswith(TEST_HINTS) or any(x in p.parts for x in ("tests","test")):
            test_files.add(rel)
        for needle in needles:
            if len(needle)>2 and re.search(r"(?<![A-Za-z0-9_])"+re.escape(needle)+r"(?![A-Za-z0-9_])",text,re.I):
                affected.add(rel)
                if p.stem.lower().startswith(TEST_HINTS) or "test" in p.parts: test_files.add(rel)
                break
    unknown=len(affected)==len(changed)
    tests=sorted(test_files)
    if unknown or not tests: recommended=["full_regression"]
    else: recommended=["affected_tests"]+tests
    return {"status":"READY","changed_files":sorted(set(changed)),"affected_files":sorted(affected),
            "recommended_tests":recommended,"impact_unknown":unknown,
            "note":"Heuristic text-reference analysis only; unresolved or ambiguous impact requires full regression."}

def main()->int:
    p=argparse.ArgumentParser(); p.add_argument("--project-root",type=Path,default=Path.cwd()); p.add_argument("--changed",nargs="*")
    a=p.parse_args(); result=analyze(a.project_root,a.changed if a.changed else None); print(json.dumps(result,indent=2))
    return 0 if result["status"]=="READY" else 2
if __name__=="__main__": raise SystemExit(main())
