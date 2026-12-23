"""Optional setup entry point invoked by the connected IDE agent."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from environment_detector import detect
from config_manager import register
from connection_verifier import verify


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", help="Exact host MCP config path; no guessed config is modified.")
    parser.add_argument("--server", default=str(Path(__file__).with_name("server.py")))
    args = parser.parse_args()

    host = detect()
    setup = {"status": "SKIPPED", "reason": "No explicit --config supplied."}
    if args.config:
        setup = register(args.config, args.server)
    connection = verify()
    report = {"host": host, "configuration": setup, "connection": connection}
    print(json.dumps(report, indent=2))
    return 0 if setup.get("status") in {"PASS", "SKIPPED"} and connection.get("status") == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
