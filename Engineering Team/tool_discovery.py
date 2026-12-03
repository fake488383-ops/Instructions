"""Check PATH availability for tools recommended by activated Engineer profiles."""
from __future__ import annotations
import argparse,json,shutil
from pathlib import Path
from typing import Any
HERE=Path(__file__).resolve()
ROOT=HERE.parent

def discover_tools(engineer_names:list[str])->dict[str,Any]:
 if not engineer_names: raise ValueError("At least one --engineer is required")
 results=[]
 for name in engineer_names:
  profile_path=ROOT/name/"CAPABILITY_PROFILE.json"
  if not profile_path.is_file(): raise FileNotFoundError(f"Profile missing: {name}")
  profile=json.loads(profile_path.read_text(encoding="utf-8"))
  checks=[]
  for executable in profile["recommended_tools"]:
   resolved=shutil.which(executable)
   checks.append({"executable":executable,"available":resolved is not None,"resolved_path":resolved})
  results.append({"engineer":name,"tools":checks,"available_count":sum(x["available"] for x in checks),"total_count":len(checks)})
 return {"schema_version":1,"mode":"availability-only","engineers":results,"safety":{"executes_commands":False,"installs_tools":False,"network_access":False,"availability_is_not_health_check":True}}

def main()->int:
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--engineer",action="append",required=True); a=p.parse_args()
 try: print(json.dumps(discover_tools(a.engineer),indent=2)); return 0
 except Exception as exc: print(f"ERROR: {exc}"); return 2
if __name__=="__main__": raise SystemExit(main())
