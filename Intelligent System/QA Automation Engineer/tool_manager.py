"""Conservative QA tool inventory registry.

This manager validates and records ownership metadata. It deliberately does not
install or uninstall packages: package lifecycle commands must be executed by
the QA agent using the verified ecosystem/package manager and then recorded here.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "qa_tool_inventory.json"
LIMIT = 500
REQUIRED = {"ecosystem", "package_name", "version", "purpose", "source", "install_date", "last_used", "dependent_tests", "install_scope", "owner", "pinned", "core", "active"}

def load():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if data.get("owner") != "QA Automation Engineer":
        raise ValueError("Inventory owner mismatch.")
    if data.get("max_managed_tools") != LIMIT:
        raise ValueError("Unexpected inventory ceiling.")
    if not isinstance(data.get("tools"), list) or len(data["tools"]) > LIMIT:
        raise ValueError("Invalid inventory or 500-tool ceiling exceeded.")
    return data

def save(data):
    data["count"] = len(data["tools"])
    tmp = REGISTRY.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    tmp.replace(REGISTRY)

def main():
    parser = argparse.ArgumentParser(description="QA-owned tool inventory registry; does not install/uninstall packages.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    add = sub.add_parser("register")
    for field in sorted(REQUIRED):
        add.add_argument("--" + field.replace("_", "-"), required=True)
    rm = sub.add_parser("unregister")
    rm.add_argument("--ecosystem", required=True)
    rm.add_argument("--package-name", required=True)
    args = parser.parse_args()
    data = load()
    if args.cmd == "list":
        print(json.dumps(data, indent=2))
        return 0
    key = (getattr(args, "ecosystem", None), getattr(args, "package_name", None))
    existing = next((x for x in data["tools"] if (x.get("ecosystem"), x.get("package_name")) == key), None)
    if args.cmd == "register":
        item = {field: getattr(args, field) for field in REQUIRED}
        for flag in ("pinned", "core", "active"):
            value = item[flag].lower()
            if value not in ("true", "false"):
                raise ValueError(flag + " must be true or false")
            item[flag] = value == "true"
        item["dependent_tests"] = json.loads(item["dependent_tests"])
        if not isinstance(item["dependent_tests"], list):
            raise ValueError("dependent-tests must be a JSON array")
        if item["owner"] != "QA Automation Engineer":
            raise ValueError("Only QA Automation Engineer-owned tools may be registered.")
        if existing:
            raise ValueError("Tool already registered.")
        if len(data["tools"]) >= LIMIT:
            raise ValueError("500-tool ceiling reached; safe cleanup must be reviewed before registration.")
        data["tools"].append(item)
        save(data)
        print("Registered verified ownership record.")
        return 0
    if not existing:
        raise ValueError("Tool is not in QA-owned inventory.")
    if existing.get("active") or existing.get("pinned") or existing.get("core") or existing.get("dependent_tests"):
        raise ValueError("Protected tool: active, pinned, core or has dependent tests.")
    data["tools"].remove(existing)
    save(data)
    print("Inventory record removed only. This command does NOT uninstall the package.")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print("ERROR:", exc, file=sys.stderr)
        raise SystemExit(2)
