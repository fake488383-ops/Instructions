from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import venv
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VERSION = "1.0.0"
MAX_TOOLS_PER_ENGINEER = 1000
PACKAGE_PATTERN = re.compile(r"^(?:@[A-Za-z0-9][A-Za-z0-9._-]*/)?[A-Za-z0-9][A-Za-z0-9._-]{0,199}$")
ROOT = Path(__file__).resolve().parents[3]
TEAM_DIR = ROOT / "Intelligent System" / "Engineer Team"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def save(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temp.replace(path)


def engineer_paths(name: str) -> tuple[Path, Path, Path]:
    folder = (TEAM_DIR / name).resolve()
    if folder.parent != TEAM_DIR.resolve() or not folder.is_dir():
        raise ValueError(f"Unknown Engineer folder: {name}")
    tools = folder / "Tools"
    manifest = tools / "manifest.json"
    inventory = tools / "inventory.json"
    return tools, manifest, inventory


def load_engineer(name: str) -> tuple[Path, dict[str, Any], dict[str, Any]]:
    tools, manifest_path, inventory_path = engineer_paths(name)
    manifest = load(manifest_path, {"schema_version": 1, "engineer": name, "max_managed_tools": MAX_TOOLS_PER_ENGINEER, "tools": []})
    inventory = load(inventory_path, {"schema_version": 1, "engineer": name, "tools": []})
    manifest.setdefault("tools", [])
    inventory.setdefault("tools", [])
    return tools, manifest, inventory


def save_engineer(tools: Path, manifest: dict[str, Any], inventory: dict[str, Any]) -> None:
    save(tools / "manifest.json", manifest)
    save(tools / "inventory.json", inventory)


def safe_id(value: str) -> str:
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,79}", value):
        raise ValueError("tool_id must use lowercase letters, digits, dot, underscore or hyphen.")
    return value


def safe_package(value: str) -> str:
    if not PACKAGE_PATTERN.fullmatch(value) or value.startswith("-") or ".." in value:
        raise ValueError("Invalid package identifier.")
    return value


def run(command: list[str], timeout: int = 1800) -> None:
    print("$ " + " ".join(command))
    subprocess.run(command, check=True, timeout=timeout)


def log_event(tools: Path, action: str, details: dict[str, Any]) -> None:
    log_dir = tools / "Logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    with (log_dir / "lifecycle.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps({"timestamp": utc_now(), "action": action, **details}, ensure_ascii=False) + "\n")


def installed_version(manager: str, env_dir: Path, package: str) -> str:
    if manager == "pip":
        result = subprocess.run([str(env_python(env_dir)), "-m", "pip", "show", package],
                                check=True, capture_output=True, text=True, timeout=120)
        match = re.search(r"^Version:\s*(.+)$", result.stdout, re.MULTILINE)
        return match.group(1).strip() if match else "verified-version-unknown"
    npm = shutil.which("npm")
    if not npm:
        raise RuntimeError("npm is unavailable.")
    result = subprocess.run([npm, "list", "--prefix", str(env_dir), "--depth=0", "--json", package],
                            check=True, capture_output=True, text=True, timeout=120)
    data = json.loads(result.stdout or "{}")
    dependency = data.get("dependencies", {}).get(package, {})
    return str(dependency.get("version", "verified-version-unknown"))


def env_python(env_dir: Path) -> Path:
    return env_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def ensure_tool(engineer: str, tool_id: str, manager: str, package: str, version: str = "") -> None:
    tool_id, package = safe_id(tool_id), safe_package(package)
    if manager not in {"pip", "npm"}:
        raise ValueError("Supported isolated managers are pip and npm. Do not use system-wide installers.")
    tools, manifest, inventory = load_engineer(engineer)
    entries = {x["tool_id"]: x for x in manifest["tools"]}
    if tool_id not in entries and len(entries) >= min(int(manifest.get("max_managed_tools", MAX_TOOLS_PER_ENGINEER)), MAX_TOOLS_PER_ENGINEER):
        raise RuntimeError("Engineer tool limit reached (maximum 1,000 managed tools). Run safe cleanup or retire an unused tool.")
    env_dir = tools / "Environments" / tool_id
    env_dir.parent.mkdir(parents=True, exist_ok=True)
    spec = package + (("==" + version) if manager == "pip" and version else ("@" + version if manager == "npm" and version else ""))
    if manager == "pip":
        if not env_python(env_dir).exists():
            venv.EnvBuilder(with_pip=True, clear=False).create(env_dir)
        run([str(env_python(env_dir)), "-m", "pip", "install", "--only-binary=:all:", "--index-url", "https://pypi.org/simple", spec])
        verify_cmd = [str(env_python(env_dir)), "-m", "pip", "show", package]
    else:
        npm = shutil.which("npm")
        if not npm:
            raise RuntimeError("npm is not available on PATH. Install Node.js/npm in the host environment first; administrator access is not requested.")
        env_dir.mkdir(parents=True, exist_ok=True)
        run([npm, "install", "--prefix", str(env_dir), "--registry", "https://registry.npmjs.org/", "--ignore-scripts", "--no-audit", "--no-fund", spec])
        verify_cmd = [npm, "list", "--prefix", str(env_dir), "--depth=0", package]
    subprocess.run(verify_cmd, check=True, timeout=120)
    actual_version = installed_version(manager, env_dir, package)
    entry = {"tool_id": tool_id, "manager": manager, "package": package, "version": actual_version,
             "requested_version": version or "latest",
             "environment": str(env_dir.relative_to(tools)), "installed_at": utc_now(), "last_used_at": utc_now(),
             "status": "VERIFIED", "registry": "https://pypi.org/simple" if manager == "pip" else "https://registry.npmjs.org/"}
    entries[tool_id] = entry
    manifest["tools"] = list(entries.values())
    inv = {x["tool_id"]: x for x in inventory["tools"]}
    inv[tool_id] = dict(entry)
    inventory["tools"] = list(inv.values())
    save_engineer(tools, manifest, inventory)
    log_event(tools, "INSTALL", {"tool_id": tool_id, "package": package, "manager": manager, "version": actual_version, "status": "VERIFIED"})
    print(json.dumps({"status": "VERIFIED", "engineer": engineer, "tool": entry}, indent=2))


def verify_tool(engineer: str, tool_id: str) -> None:
    tools, manifest, inventory = load_engineer(engineer)
    entry = next((x for x in manifest["tools"] if x["tool_id"] == safe_id(tool_id)), None)
    if not entry:
        raise ValueError("Tool is not registered in this Engineer's manifest.")
    env_dir = (tools / entry["environment"]).resolve()
    if tools.resolve() not in env_dir.parents:
        raise ValueError("Unsafe tool environment path.")
    if entry["manager"] == "pip":
        cmd = [str(env_python(env_dir)), "-m", "pip", "show", entry["package"]]
    else:
        npm = shutil.which("npm")
        if not npm:
            raise RuntimeError("npm is unavailable.")
        cmd = [npm, "list", "--prefix", str(env_dir), "--depth=0", entry["package"]]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    status = "VERIFIED" if result.returncode == 0 else "FAILED"
    entry["last_verified_at"] = utc_now()
    entry["status"] = status
    if result.returncode == 0:
        entry["version"] = installed_version(entry["manager"], env_dir, entry["package"])
    for item in inventory["tools"]:
        if item["tool_id"] == tool_id:
            item.update(entry)
    save_engineer(tools, manifest, inventory)
    log_event(tools, "VERIFY", {"tool_id": tool_id, "status": status})
    print(json.dumps({"status": status, "tool_id": tool_id, "stdout": result.stdout[-4000:], "stderr": result.stderr[-4000:]}, indent=2))
    if result.returncode:
        raise SystemExit(result.returncode)



def update_tool(engineer: str, tool_id: str) -> None:
    tools, manifest, inventory = load_engineer(engineer)
    tool_id = safe_id(tool_id)
    entry = next((x for x in manifest["tools"] if x["tool_id"] == tool_id), None)
    if not entry:
        raise ValueError("Tool is not registered.")
    active_ids = set(filter(None, os.environ.get("INTELLIGENT_SYSTEM_ACTIVE_TOOL_IDS", "").split(",")))
    if tool_id in active_ids:
        raise RuntimeError("Cannot update a tool marked active in the current task.")
    env_dir = (tools / entry["environment"]).resolve()
    if tools.resolve() not in env_dir.parents:
        raise ValueError("Unsafe tool environment path.")
    backup = env_dir.with_name(env_dir.name + ".rollback")
    if backup.exists():
        shutil.rmtree(backup)
    if env_dir.exists():
        shutil.copytree(env_dir, backup)
    try:
        package_spec = entry["package"]
        version = entry.get("requested_version", "latest")
        if version and version != "latest":
            package_spec += (("==" + version) if entry["manager"] == "pip" else ("@" + version))
        if entry["manager"] == "pip":
            run([str(env_python(env_dir)), "-m", "pip", "install", "--upgrade", "--only-binary=:all:",
                 "--index-url", "https://pypi.org/simple", package_spec])
            check = [str(env_python(env_dir)), "-m", "pip", "show", entry["package"]]
        elif entry["manager"] == "npm":
            npm = shutil.which("npm")
            if not npm:
                raise RuntimeError("npm is unavailable.")
            if version == "latest":
                package_spec = entry["package"] + "@latest"
            run([npm, "install", "--prefix", str(env_dir), "--registry", "https://registry.npmjs.org/",
                 "--ignore-scripts", "--no-audit", "--no-fund", package_spec])
            check = [npm, "list", "--prefix", str(env_dir), "--depth=0", entry["package"]]
        else:
            raise ValueError("Unsupported package manager.")
        subprocess.run(check, check=True, timeout=120)
        entry["version"] = installed_version(entry["manager"], env_dir, entry["package"])
        entry["updated_at"] = utc_now()
        entry["last_verified_at"] = utc_now()
        entry["last_used_at"] = utc_now()
        entry["status"] = "VERIFIED"
        for item in inventory["tools"]:
            if item["tool_id"] == tool_id:
                item.update(entry)
        save_engineer(tools, manifest, inventory)
        log_event(tools, "UPDATE", {"tool_id": tool_id, "version": entry["version"], "status": "VERIFIED"})
        if backup.exists():
            shutil.rmtree(backup)
        print(json.dumps({"status": "UPDATED_AND_VERIFIED", "engineer": engineer, "tool": entry}, indent=2))
    except Exception:
        if env_dir.exists():
            shutil.rmtree(env_dir)
        if backup.exists():
            backup.rename(env_dir)
        entry["status"] = "ROLLED_BACK_AFTER_UPDATE_FAILURE"
        save_engineer(tools, manifest, inventory)
        log_event(tools, "UPDATE_ROLLBACK", {"tool_id": tool_id, "status": "ROLLED_BACK"})
        raise

def remove_tool(engineer: str, tool_id: str) -> None:
    tools, manifest, inventory = load_engineer(engineer)
    tool_id = safe_id(tool_id)
    entry = next((x for x in manifest["tools"] if x["tool_id"] == tool_id), None)
    if not entry:
        raise ValueError("Tool is not registered.")
    env_dir = (tools / entry["environment"]).resolve()
    if tools.resolve() not in env_dir.parents or env_dir == tools.resolve():
        raise ValueError("Refusing to remove a path outside this Engineer's Tools directory.")
    if env_dir.exists():
        shutil.rmtree(env_dir)
    manifest["tools"] = [x for x in manifest["tools"] if x["tool_id"] != tool_id]
    inventory["tools"] = [x for x in inventory["tools"] if x["tool_id"] != tool_id]
    save_engineer(tools, manifest, inventory)
    log_event(tools, "REMOVE", {"tool_id": tool_id, "status": "REMOVED"})
    print(json.dumps({"status": "REMOVED", "engineer": engineer, "tool_id": tool_id}))


def touch_tool(engineer: str, tool_id: str) -> None:
    tools, manifest, inventory = load_engineer(engineer)
    entry = next((x for x in manifest["tools"] if x["tool_id"] == safe_id(tool_id)), None)
    if not entry:
        raise ValueError("Tool is not registered.")
    entry["last_used_at"] = utc_now()
    for item in inventory["tools"]:
        if item["tool_id"] == tool_id:
            item["last_used_at"] = entry["last_used_at"]
    save_engineer(tools, manifest, inventory)
    log_event(tools, "TOUCH", {"tool_id": tool_id, "status": "USED"})


def list_tools(engineer: str) -> None:
    _, manifest, inventory = load_engineer(engineer)
    print(json.dumps({"engineer": engineer, "limit": MAX_TOOLS_PER_ENGINEER,
                      "registered": len(manifest["tools"]), "tools": inventory["tools"]}, indent=2))


def prune_tools(engineer: str, inactive_days: int, apply: bool) -> None:
    tools, manifest, inventory = load_engineer(engineer)
    cutoff = time.time() - max(1, inactive_days) * 86400
    active = set(os.environ.get("INTELLIGENT_SYSTEM_ACTIVE_TOOL_IDS", "").split(","))
    candidates = []
    for item in manifest["tools"]:
        if item["tool_id"] in active or item.get("pinned") or item.get("required"):
            continue
        stamp = item.get("last_used_at") or item.get("installed_at")
        try:
            parsed = datetime.fromisoformat(stamp.replace("Z", "+00:00")).timestamp()
        except (ValueError, AttributeError):
            continue
        if parsed < cutoff:
            candidates.append(item["tool_id"])
    print(json.dumps({"engineer": engineer, "inactive_days": inactive_days, "candidates": candidates,
                      "mode": "APPLY" if apply else "DRY_RUN"}, indent=2))
    if apply:
        for tool_id in candidates:
            remove_tool(engineer, tool_id)


def maintain_tools(engineer: str) -> None:
    _, manifest, _ = load_engineer(engineer)
    active_ids = set(filter(None, os.environ.get("INTELLIGENT_SYSTEM_ACTIVE_TOOL_IDS", "").split(",")))
    results = []
    for item in list(manifest["tools"]):
        tool_id = item["tool_id"]
        if tool_id in active_ids or item.get("pinned") or item.get("required"):
            results.append({"tool_id": tool_id, "status": "SKIPPED_ACTIVE_OR_PROTECTED"})
            continue
        try:
            update_tool(engineer, tool_id)
            results.append({"tool_id": tool_id, "status": "UPDATED_AND_VERIFIED"})
        except Exception as exc:
            results.append({"tool_id": tool_id, "status": "UPDATE_FAILED_ROLLED_BACK_OR_UNCHANGED", "reason": str(exc)})
    prune_tools(engineer, 90, True)
    print(json.dumps({"engineer": engineer, "maintenance": results}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Isolated per-Engineer tool lifecycle manager.")
    parser.add_argument("--engineer", required=True, help="Exact Engineer folder name.")
    sub = parser.add_subparsers(dest="action", required=True)
    p = sub.add_parser("ensure"); p.add_argument("--tool-id", required=True); p.add_argument("--manager", choices=["pip", "npm"], required=True); p.add_argument("--package", required=True); p.add_argument("--version", default="")
    p = sub.add_parser("verify"); p.add_argument("--tool-id", required=True)
    p = sub.add_parser("update"); p.add_argument("--tool-id", required=True)
    p = sub.add_parser("remove"); p.add_argument("--tool-id", required=True)
    p = sub.add_parser("touch"); p.add_argument("--tool-id", required=True)
    sub.add_parser("list")
    p = sub.add_parser("prune"); p.add_argument("--inactive-days", type=int, default=90); p.add_argument("--dry-run", action="store_true", help="Preview cleanup without removing candidates.")
    sub.add_parser("maintain", help="Update inactive tools, verify them, and automatically remove safe 90-day inactive tools.")
    args = parser.parse_args()
    if args.action == "ensure": ensure_tool(args.engineer, args.tool_id, args.manager, args.package, args.version)
    elif args.action == "verify": verify_tool(args.engineer, args.tool_id)
    elif args.action == "update": update_tool(args.engineer, args.tool_id)
    elif args.action == "remove": remove_tool(args.engineer, args.tool_id)
    elif args.action == "touch": touch_tool(args.engineer, args.tool_id)
    elif args.action == "list": list_tools(args.engineer)
    elif args.action == "prune": prune_tools(args.engineer, args.inactive_days, not args.dry_run)
    elif args.action == "maintain": maintain_tools(args.engineer)


if __name__ == "__main__":
    main()
