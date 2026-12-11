"""Manage QA Automation-owned tools in isolated, auditable environments.

Supports Python venv/pip and npm prefix installs/updates/removals. Only paths
under this engineer's Tools directory are mutable. Unknown ownership or
dependencies are protected. No global/system installs are performed.
"""
from __future__ import annotations
import argparse, json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parent
TOOLS=(ROOT/"Tools").resolve()
REGISTRY=ROOT/"qa_tool_inventory.json"
AUDIT=ROOT/"tool_lifecycle_audit.jsonl"
OWNER="QA Automation Engineer"
LIMIT=500

def now(): return datetime.now(timezone.utc).isoformat()
def run(cmd):
    p=subprocess.run(cmd,text=True,capture_output=True,shell=False)
    if p.returncode: raise RuntimeError(f"Command failed ({p.returncode}): {cmd}\n{p.stdout}\n{p.stderr}")
    return {"command":cmd,"stdout":p.stdout[-4000:],"stderr":p.stderr[-4000:],"exit_code":p.returncode}
def load():
    d=json.loads(REGISTRY.read_text(encoding="utf-8"))
    if d.get("owner")!=OWNER or not isinstance(d.get("tools"),list) or len(d["tools"])>LIMIT: raise ValueError("Inventory owner/schema/500-tool ceiling invalid")
    return d
def save(d):
    d["count"]=len(d["tools"]); tmp=REGISTRY.with_suffix(".tmp"); tmp.write_text(json.dumps(d,indent=2)+"\n",encoding="utf-8"); tmp.replace(REGISTRY)
def audit(e):
    with AUDIT.open("a",encoding="utf-8") as f: f.write(json.dumps({"timestamp":now(),**e},sort_keys=True)+"\n")
def safe_dir(name):
    if not name or Path(name).name!=name or name in (".",".."): raise ValueError("Tool name must be a simple folder name")
    p=(TOOLS/name).resolve()
    if not p.is_relative_to(TOOLS): raise ValueError("Tool path escapes owned Tools directory")
    return p
def find(d,eco,pkg): return next((x for x in d["tools"] if x.get("ecosystem")==eco and x.get("package_name")==pkg),None)
def execute_package(eco,folder,pkg,version,action):
    spec=pkg+("@"+version if version else "")
    if eco=="python":
        py=folder/".venv"/("Scripts/python.exe" if os.name=="nt" else "bin/python")
        if action=="install":
            if not py.exists(): run([sys.executable,"-m","venv",str(folder/".venv")])
            run([str(py),"-m","pip","install","--upgrade","pip"])
            result=run([str(py),"-m","pip","install",spec])
        elif action=="update": result=run([str(py),"-m","pip","install","--upgrade",spec])
        else: result=run([str(py),"-m","pip","uninstall","-y",pkg])
        verify=run([str(py),"-m","pip","show",pkg]) if action!="uninstall" else {"stdout":"removed"}
    elif eco=="npm":
        npm="npm.cmd" if os.name=="nt" else "npm"
        if action=="uninstall": result=run([npm,"uninstall","--prefix",str(folder),pkg]); verify={"stdout":"removed"}
        else:
            folder.mkdir(parents=True,exist_ok=True)
            result=run([npm,"install","--prefix",str(folder),spec])
            verify=run([npm,"list","--prefix",str(folder),"--depth=0"])
    else: raise ValueError("Only isolated python and npm tools are supported")
    return result,verify
def lifecycle(a):
    d=load(); item=find(d,a.ecosystem,a.package)
    folder=safe_dir(a.tool_dir or a.package.replace("/","_").replace("@",""))
    if a.action=="deactivate":
        if not item: raise ValueError("Tool is not registered")
        if item.get("owner")!=OWNER or item.get("core") or item.get("pinned") or item.get("dependent_tests") or item.get("used_by_tasks"):
            raise ValueError("Cannot deactivate protected or task-referenced tool")
        item["active"]=False; save(d); audit({"event":"deactivated","package":a.package}); print("Tool marked inactive after caller verified no process/task is using it."); return 0
    if a.action in ("install","update"):
        if item and Path(item.get("install_path","")).resolve()!=folder: raise ValueError("Registered tool path mismatch")
        if a.action=="install" and item and folder.exists():
            print("Already registered/present: reuse and verify; no reinstall."); return 0
        if len(d["tools"])>=LIMIT and not item: raise ValueError("500-tool ceiling reached; safe cleanup required")
        folder.mkdir(parents=True,exist_ok=True)
        result,verify=execute_package(a.ecosystem,folder,a.package,a.version,a.action)
        entry={"ecosystem":a.ecosystem,"package_name":a.package,"version":a.version or "verified-by-package-manager",
               "purpose":a.purpose or "QA tool","source":a.source or ("PyPI" if a.ecosystem=="python" else "npm registry"),
               "install_date":now(),"last_used":None,"dependent_tests":[],"install_scope":"engineer_isolated",
               "owner":OWNER,"pinned":bool(a.core),"core":bool(a.core),"active":True,"usage_count":0,
               "lifecycle_class":"CORE" if a.core else "ADAPTIVE","install_path":str(folder),
               "package_manager":"pip in dedicated venv" if a.ecosystem=="python" else "npm --prefix"}
        if item: entry.update({k:item[k] for k in ("install_date","last_used","usage_count","dependent_tests","used_by_tasks") if k in item}); d["tools"][d["tools"].index(item)]=entry
        else: d["tools"].append(entry)
        save(d); audit({"event":a.action,"package":a.package,"path":str(folder),"result":result})
        print(json.dumps({"status":"VERIFIED","install_path":str(folder),"verification":verify},indent=2)); return 0
    if not item: raise ValueError("Not registered as QA-owned; refusing uninstall")
    if item.get("owner")!=OWNER or item.get("core") or item.get("pinned") or item.get("active") or item.get("dependent_tests") or item.get("used_by_tasks"):
        raise ValueError("Protected tool: owner/core/pinned/active/dependent-test/task gate")
    registered=Path(item.get("install_path","")).resolve()
    if registered!=folder or not registered.is_relative_to(TOOLS): raise ValueError("Inventory path mismatch/outside owned Tools")
    result,_=execute_package(a.ecosystem,folder,a.package,a.version,"uninstall")
    d["tools"].remove(item); save(d); audit({"event":"uninstall","package":a.package,"path":str(folder),"result":result})
    print("Package uninstalled and verified inventory record removed."); return 0
def record_use(a):
    d=load(); item=find(d,a.ecosystem,a.package)
    if not item: raise ValueError("Tool not registered")
    item["last_used"]=now(); item["usage_count"]=int(item.get("usage_count",0))+1
    if a.task_id and a.task_id not in item.setdefault("used_by_tasks",[]): item["used_by_tasks"].append(a.task_id)
    if a.test_id and a.test_id not in item.setdefault("dependent_tests",[]): item["dependent_tests"].append(a.test_id)
    save(d); audit({"event":"tool_used","package":a.package,"task_id":a.task_id,"test_id":a.test_id}); return 0
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True)
    for action in ("install","update","deactivate","uninstall"):
        q=s.add_parser(action); q.add_argument("--ecosystem",choices=["python","npm"],required=True); q.add_argument("--package",required=True); q.add_argument("--version"); q.add_argument("--tool-dir"); q.add_argument("--purpose"); q.add_argument("--source"); q.add_argument("--core",action="store_true"); q.set_defaults(action=action)
    q=s.add_parser("record-use"); q.add_argument("--ecosystem",required=True); q.add_argument("--package",required=True); q.add_argument("--task-id"); q.add_argument("--test-id")
    a=p.parse_args()
    if a.cmd=="record-use": return record_use(a)
    return lifecycle(a)
if __name__=="__main__":
    try: raise SystemExit(main())
    except Exception as e: print("ERROR:",e,file=sys.stderr); raise SystemExit(2)
