"""Intelligence Engine local planner diagnostics.

Host actions are performed by the connected Kilo Code agent through MCP.
This entry point does not create an AgentAdapter or pretend to control the host.
"""
import argparse
import json
import os
from pathlib import Path

from Core.state import StateStore
from Coordination.coordinator import Coordinator

ROOT = Path(__file__).resolve().parent


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-check", action="store_true")
    parser.add_argument("--state", default=os.environ.get(
        "INTELLIGENT_ENGINE_STATE", str(ROOT / "Runtime" / "engine_state.sqlite3")))
    parser.add_argument("--max-parallel", type=int, default=4)
    args = parser.parse_args()

    if not args.self_check:
        parser.error("Use --self-check for local diagnostics. Live workflow is driven by Kilo Code through MCP.")
    if args.max_parallel < 1:
        parser.error("--max-parallel must be at least 1")

    store = StateStore(args.state)
    print(json.dumps({
        "engine": "Autonomous Intelligent Engine",
        "status": "LOCAL_CORE_AVAILABLE",
        "state_database": str(store.path),
        "coordinator": "PURE_WORK_PACKAGE_PLANNER",
        "max_parallel_work_packages": args.max_parallel,
        "host_executor": "CONNECTED_KILO_CODE_VIA_MCP",
        "adapter_layer": False,
        "scope": "SQLite initialization and planner availability only; live MCP/host execution must be verified separately."
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
