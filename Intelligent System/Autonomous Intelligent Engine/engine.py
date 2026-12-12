"""Local Engine-core diagnostic entry point; does not simulate host control."""
import argparse,json,os
from pathlib import Path
from Core.state import StateStore
ROOT=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser(); p.add_argument("--self-check",action="store_true"); p.add_argument("--state",default=os.environ.get("INTELLIGENT_ENGINE_STATE",str(ROOT/"Runtime"/"engine_state.sqlite3"))); a=p.parse_args()
    if not a.self_check: p.error("Host integration must provide AgentAdapter. Use --self-check for local diagnostics.")
    s=StateStore(a.state); print(json.dumps({"engine":"Autonomous Intelligent Engine","status":"LOCAL_CORE_AVAILABLE","state_database":str(s.path),"agent":"NOT_CONNECTED_BY_THIS_COMMAND","scope":"SQLite core initialization only."},indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
