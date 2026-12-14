import json
from pathlib import Path
class KnowledgeStore:
 def __init__(self,path):self.path=Path(path)
 def load(self):
  if not self.path.exists():return []
  data=json.loads(self.path.read_text(encoding="utf-8"))
  if not isinstance(data,list):raise ValueError("Knowledge store must be a JSON list.")
  return data
 def append(self,record):
  rows=self.load();rows.append(record);self.path.parent.mkdir(parents=True,exist_ok=True);self.path.write_text(json.dumps(rows,indent=2),encoding="utf-8")
