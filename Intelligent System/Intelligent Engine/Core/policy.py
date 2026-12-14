import json
from pathlib import Path
from dataclasses import dataclass
@dataclass
class GovernancePolicy:
 require_evidence_for_pass:bool=True
 qa_order:tuple=("QA Automation Engineer","QA Testing Engineer")
 max_retries:int=1
 @classmethod
 def from_file(cls,path=None):
  p=Path(path) if path else Path(__file__).resolve().parents[1]/"config"/"governance.json"
  if not p.exists():return cls()
  d=json.loads(p.read_text(encoding="utf-8"));return cls(bool(d.get("require_evidence_for_pass",True)),tuple(d.get("qa_order",["QA Automation Engineer","QA Testing Engineer"])),int(d.get("max_retries",1)))
