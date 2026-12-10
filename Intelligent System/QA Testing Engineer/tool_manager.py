"""QA Testing Engineer-owned tool inventory validator and registry.

This manager records verified ownership metadata only. It does not install or
uninstall packages; the engineer performs permitted isolated installation,
verifies it, then registers the result here.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "qa_tool_inventory.json"
LIMIT = 500
OWNER = "QA Testing Engineer"
REQUIRED = {
    "ecosystem", "package_name", "version", "purpose", "source",
    "install_date", "last_used", "dependent_tests", "install_scope",
    "install_path", "package_manager", "owner", "pinned", "core",
    "active", "usage_count", "lifecycle_class"
}

def load():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if data.get("owner") != OWNER:
        raise ValueError("Inventory owner mismatch.")
    if data.get("max_managed_tools") != LIMIT:
        raise ValueError("Unexpected inventory ceiling.")
    tools = data.get("tools")
    if not isinstance(tools, list) or len(tools) > LIMIT:
        raise ValueError("Invalid inventory or 500-tool ceiling exceeded.")
    return data

def save(data):
    data["count"] = len(data["tools"])
    tmp = REGISTRY.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    tmp.replace(REGISTRY)

def main():
    parser = argparse.ArgumentParser(description="QA Testing-owned tool inventory; no package installation/removal.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    add = sub.add_parser("register")
    for field in sorted(REQUIRED):
        add.add_argument("--" + field.replace("_", "-"), required=True)
    remove = sub.add_parser("unregister")
    remove.add_argument("--ecosystem", required=True)
    remove.add_argument("--package-name", required=True)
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
        item["usage_count"] = int(item["usage_count"])
        if item["owner"] != OWNER:
            raise ValueError("Only QA Testing Engineer-owned tools may be registered.")
        install_path = Path(item["install_path"]).resolve()
        allowed_root = (ROOT / "Tools").resolve()
        if not install_path.is_relative_to(allowed_root):
            raise ValueError("Install path must remain inside QA Testing Engineer/Tools.")
        if not install_path.exists():
            raise ValueError("Install path does not exist; verify installation before registration.")
        if existing:
            raise ValueError("Tool already registered.")
        if len(data["tools"]) >= LIMIT:
            raise ValueError("500-tool ceiling reached; review safe cleanup before registration.")
        data["tools"].append(item)
        save(data)
        print("Registered verified QA Testing-owned tool.")
        return 0
    if not existing:
        raise ValueError("Tool is not in QA Testing-owned inventory.")
    if existing.get("active") or existing.get("pinned") or existing.get("core") or existing.get("dependent_tests"):
        raise ValueError("Protected tool: active, pinned, core or has dependent tests.")
    data["tools"].remove(existing)
    save(data)
    print("Inventory record removed only; package was NOT uninstalled.")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print("ERROR:", exc, file=sys.stderr)
        raise SystemExit(2)
