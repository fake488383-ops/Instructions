"""Validate that all 14 Engineer folders have valid unique capability profiles."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
from typing import Any
HERE=Path(__file__).resolve()
ROOT=HERE.parent
REQUIRED={"schema_version","engineer","profile_id","domain_summary","task_keywords","capabilities","inputs","outputs","recommended_tools","collaborates_with","verification_focus","operating_rules"}

def validate_registry(root:str|Path=ROOT,expected_count:int=14)->dict[str,Any]:
 base=Path(root).resolve()
 folders=sorted(p for p in base.iterdir() if p.is_dir() and (p/"ENGINEER.md").is_file())
 errors=[]; profiles=[]; ids=set()
 for folder in folders:
  path=folder/"CAPABILITY_PROFILE.json"
  if not path.is_file(): errors.append(f"{folder.name}: missing CAPABILITY_PROFILE.json"); continue
  try: data=json.loads(path.read_text(encoding="utf-8"))
  except (OSError,json.JSONDecodeError) as exc: errors.append(f"{folder.name}: invalid JSON: {exc}"); continue
  if not isinstance(data,dict):
   errors.append(f"{folder.name}: capability profile root must be a JSON object")
   continue
  missing=sorted(REQUIRED-set(data))
  if missing: errors.append(f"{folder.name}: missing fields: {', '.join(missing)}")
  if data.get("schema_version") != 1: errors.append(f"{folder.name}: schema_version must be 1")
  if data.get("engineer")!=folder.name: errors.append(f"{folder.name}: engineer name mismatch")
  if not isinstance(data.get("domain_summary"),str) or not data.get("domain_summary","").strip():
   errors.append(f"{folder.name}: domain_summary must be a non-empty string")
  pid=data.get("profile_id","")
  if not isinstance(pid,str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",pid): errors.append(f"{folder.name}: invalid profile_id")
  if isinstance(pid,str):
   if pid in ids: errors.append(f"{folder.name}: duplicate profile_id {pid}")
   ids.add(pid)
  for key in REQUIRED-{"schema_version","engineer","profile_id","domain_summary"}:
   values=data.get(key)
   if not isinstance(values,list) or not values:
    errors.append(f"{folder.name}: {key} must be a non-empty list")
   elif any(not isinstance(value,str) or not value.strip() for value in values):
    errors.append(f"{folder.name}: {key} must contain only non-empty strings")
  executables=data.get("tool_executables",[])
  if not isinstance(executables,list): errors.append(f"{folder.name}: tool_executables must be a list")
  else:
   for executable in executables:
    if not isinstance(executable,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*",executable):
     errors.append(f"{folder.name}: invalid tool executable identifier: {executable!r}")
  profiles.append({"engineer":folder.name,"profile_id":pid})
 if len(folders)!=expected_count: errors.append(f"Expected {expected_count} Engineer folders; found {len(folders)}")
 if len(profiles)!=expected_count: errors.append(f"Expected {expected_count} valid profiles; found {len(profiles)}")
 return {"schema_version":1,"engineer_folders":len(folders),"valid_profiles":len(profiles),"expected_engineers":expected_count,"profiles":profiles,"errors":errors,"passed":not errors}

def main()->int:
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--root",default=str(ROOT)); a=p.parse_args()
 result=validate_registry(a.root); print(json.dumps(result,indent=2)); return 0 if result["passed"] else 1
if __name__=="__main__": raise SystemExit(main())
