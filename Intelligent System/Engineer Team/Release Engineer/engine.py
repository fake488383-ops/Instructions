"""Entry point; the connected Intelligent Engine supplies an approved IDE-agent adapter."""
import json
from pathlib import Path
from execution import execute
from reporter import report
ROOT=Path(__file__).resolve().parent
def load(name): return json.loads((ROOT/name).read_text(encoding="utf-8"))
def run_task(task, agent_adapter, approval_provider=None):
 p,c,s=load("permissions.json"),load("capabilities.json"),load("configuration.json")
 if not s.get("enabled"): raise RuntimeError("Engineer disabled")
 if not task.get("task_id") or not task.get("prompt"): raise ValueError("task_id and prompt required")
 return report(task,execute(task,p,c,agent_adapter,approval_provider),p)
