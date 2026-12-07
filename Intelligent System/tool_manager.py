"""Centralized allowlisted test-tool manager with reuse, inventory limits and safe cleanup."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
HOME = DATA / "tool-manager"
VENV = HOME / "venv"
STATE = HOME / "installed_tools.json"
MAX_TOOLS = 150
MAX_INSTALLED_TOOLS = 150
MAX_HISTORY = 500
MAX_TIMEOUT = 300
UNUSED_RETENTION_DAYS = 30
CATALOG = {
    "pytest": {"package": "pytest>=8,<9", "module": "pytest", "command": "pytest"},
    "ruff": {"package": "ruff>=0.8,<1", "module": "ruff", "command": "ruff"},
    "pyright": {"package": "pyright>=1.1,<2", "module": "pyright", "command": "pyright"},
    "coverage": {"package": "coverage>=7,<8", "module": "coverage", "command": "coverage"},
    "httpx": {"package": "httpx>=0.27,<1", "module": "httpx", "command": ""},
    "requests": {"package": "requests>=2.31,<3", "module": "requests", "command": ""},
}
EXCLUDED_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache", "build", "dist"}


def now():
    return datetime.now(timezone.utc).isoformat()


def _parse_time(value):
    try:
        return datetime.fromisoformat(value)
    except (TypeError, ValueError):
        return None


def load():
    if not STATE.exists():
        return {"schema_version": 1, "tools": {}, "history": [], "pending": {}}
    data = json.loads(STATE.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("tools"), dict):
        raise ValueError("Invalid tool inventory")
    data.setdefault("pending", {})
    data.setdefault("history", [])
    return data


def save(data):
    HOME.mkdir(parents=True, exist_ok=True)
    data["history"] = data.get("history", [])[-MAX_HISTORY:]
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    tmp.replace(STATE)


def _record(data, action, name=None, status="PASS", **details):
    entry = {"action": action, "at": now(), "status": status, **details}
    if name:
        entry["name"] = name
    data.setdefault("history", []).append(entry)
    data["history"] = data["history"][-MAX_HISTORY:]


def python_exe():
    return VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def exe(name):
    return VENV / ("Scripts" if os.name == "nt" else "bin") / (name + (".exe" if os.name == "nt" else ""))


def runtime_environment(tool_name=None):
    HOME.mkdir(parents=True, exist_ok=True)
    local_tmp = HOME / "tmp"
    local_tmp.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["PIP_CACHE_DIR"] = str(HOME / "pip-cache")
    env["TMP"] = env["TEMP"] = env["TMPDIR"] = str(local_tmp)
    if tool_name == "pyright":
        env["PYRIGHT_PYTHON_CACHE_DIR"] = str(HOME / "pyright-cache")
        env["PYRIGHT_PYTHON_ENV_DIR"] = str(HOME / "pyright-node-env")
    return env


def run(args, timeout=60, cwd=None, env=None):
    return subprocess.run(args, capture_output=True, text=True, shell=False, timeout=timeout, cwd=cwd, env=env)


def list_tools():
    data = load()
    return {
        "catalog": CATALOG,
        "catalog_count": len(CATALOG),
        "max_catalog_entries": MAX_TOOLS,
        "max_installed_tools": MAX_INSTALLED_TOOLS,
        "installed_count": len(data["tools"]),
        "installed": data["tools"],
        "environment": str(VENV),
        "installation_root": str(HOME),
        "cleanup_retention_days": UNUSED_RETENTION_DAYS,
    }


def check_tool(name):
    if name not in CATALOG:
        raise ValueError("Tool is not in the approved catalog")
    if not python_exe().is_file():
        return {"name": name, "installed": False, "verified": False, "detail": "Isolated environment not created"}
    module = CATALOG[name]["module"]
    result = run([str(python_exe()), "-c", f"import {module}; print(getattr({module}, '__version__', 'installed'))"])
    if result.returncode:
        return {"name": name, "installed": False, "verified": False, "detail": result.stderr[-2000:]}
    command = CATALOG[name]["command"]
    exists = bool(exe(command).is_file()) if command else True
    return {"name": name, "installed": True, "verified": exists, "version": result.stdout.strip(),
            "command": str(exe(command)) if command else None}


def _create_environment():
    if VENV.exists():
        return
    HOME.mkdir(parents=True, exist_ok=True)
    result = run([sys.executable, "-m", "venv", str(VENV)], timeout=120, env=runtime_environment())
    if result.returncode or not python_exe().is_file():
        raise RuntimeError((result.stderr or result.stdout)[-4000:] or "Virtual environment Python executable missing")


def _mark_used(name, action="use"):
    data = load()
    entry = data["tools"].setdefault(name, {"package": CATALOG[name]["package"], "installed_at": now(), "verified": True})
    entry["last_used_at"] = now()
    entry["usage_count"] = int(entry.get("usage_count", 0)) + 1
    _record(data, action, name)
    save(data)


def cleanup_unused_tools(retention_days=UNUSED_RETENTION_DAYS, apply=False, protected_tools=None):
    """Preview by default; uninstall only stale, managed, unprotected catalog packages when apply=True."""
    retention_days = max(1, min(int(retention_days), 3650))
    protected = set(protected_tools or [])
    data = load()
    cutoff = datetime.now(timezone.utc) - timedelta(days=retention_days)
    eligible = []
    for name, entry in data["tools"].items():
        if name not in CATALOG or name in protected or entry.get("pinned", False):
            continue
        last = _parse_time(entry.get("last_used_at") or entry.get("installed_at"))
        if last is not None and last < cutoff:
            eligible.append(name)
    removed, errors = [], []
    if apply:
        for name in eligible:
            try:
                if python_exe().is_file():
                    result = run([str(python_exe()), "-m", "pip", "uninstall", "-y", name], timeout=MAX_TIMEOUT,
                                 env=runtime_environment())
                    if result.returncode:
                        raise RuntimeError((result.stderr or result.stdout)[-2000:])
                data["tools"].pop(name, None)
                _record(data, "cleanup_uninstall", name, "PASS")
                removed.append(name)
            except Exception as exc:
                errors.append({"name": name, "error": str(exc)})
                _record(data, "cleanup_uninstall", name, "FAIL", error=str(exc))
        save(data)
    return {"status": "PASS" if not errors else "FAIL", "dry_run": not apply,
            "retention_days": retention_days, "eligible": eligible, "removed": removed,
            "protected": sorted(protected), "errors": errors,
            "note": "Only managed catalog packages are considered; shared dependencies and non-catalog packages are not pruned."}


def _install_approved(name, protected_tools=None):
    if name not in CATALOG:
        raise ValueError("Tool is not in the approved catalog")
    current = check_tool(name)
    if current["verified"]:
        data = load()
        entry = data["tools"].setdefault(name, {"package": CATALOG[name]["package"], "installed_at": now()})
        entry.update({"verified": True, "version": current.get("version")})
        entry.setdefault("usage_count", 0)
        _record(data, "reuse", name)
        save(data)
        return {"status": "ALREADY_INSTALLED", "name": name, "verification": current}

    data = load()
    if name not in data["tools"] and len(data["tools"]) >= MAX_INSTALLED_TOOLS:
        cleanup = cleanup_unused_tools(apply=True, protected_tools=set(protected_tools or []) | {name})
        data = load()
        if len(data["tools"]) >= MAX_INSTALLED_TOOLS:
            raise RuntimeError("Installed-tool limit reached; no safe unused managed tool could be removed. Review cleanup report: " + str(cleanup))

    _create_environment()
    result = run([str(python_exe()), "-m", "pip", "install", "--disable-pip-version-check", CATALOG[name]["package"]],
                 timeout=MAX_TIMEOUT, env=runtime_environment(name))
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout)[-5000:])
    verification = check_tool(name)
    if not verification["verified"]:
        raise RuntimeError("Install verification failed: " + str(verification))
    data = load()
    data["tools"][name] = {"package": CATALOG[name]["package"], "installed_at": now(),
                           "last_used_at": now(), "usage_count": 0, "verified": True,
                           "version": verification["version"], "pinned": False}
    _record(data, "install", name)
    save(data)
    return {"status": "PASS", "name": name, "verification": verification, "installer_output": result.stdout[-2500:]}


def plan_install(name):
    if name not in CATALOG:
        raise ValueError("Tool is not in the approved catalog")
    if check_tool(name)["verified"]:
        return {"status": "ALREADY_INSTALLED", "name": name}
    token = str(uuid.uuid4())
    data = load()
    data["pending"][token] = {"name": name, "created_at": now()}
    save(data)
    return {"status": "APPROVAL_REQUIRED", "name": name, "package": CATALOG[name]["package"],
            "approval_token": token, "environment": str(VENV),
            "impact": "Installs only into the isolated Intelligent System environment.",
            "next_step": "Use auto_test_project for approved automatic QA setup, or explicitly approve install_tool."}


def install_tool(name, approval_token, user_approved=False):
    if name not in CATALOG:
        raise ValueError("Tool is not in the approved catalog")
    if user_approved is not True:
        raise PermissionError("Explicit user approval is required for manual installation")
    data = load()
    pending = data["pending"].get(approval_token)
    if not pending or pending["name"] != name:
        raise PermissionError("Invalid or mismatched approval token")
    result = _install_approved(name)
    data = load()
    data["pending"].pop(approval_token, None)
    save(data)
    return result


def run_tool(name, arguments=None, working_directory=None, timeout_seconds=120):
    if name not in CATALOG or not CATALOG[name]["command"]:
        raise ValueError("Tool has no approved CLI command")
    if not check_tool(name)["verified"]:
        raise RuntimeError("Install and verify this tool first")
    args = arguments or []
    if not isinstance(args, list) or any(not isinstance(item, str) for item in args):
        raise ValueError("arguments must be a list of strings")
    cwd = Path(working_directory).resolve() if working_directory else Path.cwd().resolve()
    if not cwd.is_dir():
        raise ValueError("Working directory must exist")
    timeout = max(1, min(int(timeout_seconds), MAX_TIMEOUT))
    command = [str(exe(CATALOG[name]["command"])), *args]
    try:
        result = run(command, timeout=timeout, cwd=str(cwd), env=runtime_environment(name))
        _mark_used(name, "run")
        return {"status": "PASS" if result.returncode == 0 else "FAIL", "tool": name, "command": command,
                "working_directory": str(cwd), "exit_code": result.returncode,
                "stdout": result.stdout[-10000:], "stderr": result.stderr[-10000:]}
    except subprocess.TimeoutExpired:
        _mark_used(name, "run_timeout")
        return {"status": "FAIL", "tool": name, "command": command, "detail": f"Timed out after {timeout} seconds"}


def _python_files(project):
    found = []
    for current, dirs, files in os.walk(project):
        dirs[:] = [name for name in dirs if name not in EXCLUDED_DIRS]
        if Path(current).resolve() == ROOT:
            dirs[:] = [name for name in dirs if name != "data"]
        found.extend(Path(current) / name for name in files if name.endswith(".py"))
    return found


def auto_test_project(project_directory):
    project = Path(project_directory).resolve()
    if not project.is_dir():
        raise ValueError("Project directory must exist")
    python_files = _python_files(project)
    if not python_files:
        return {"status": "NOT_APPLICABLE", "project_directory": str(project),
                "detail": "No Python source files found; no Python testing tools were installed.",
                "installations": [], "checks": []}
    has_tests = any(path.name.startswith("test_") or path.name.endswith("_test.py") for path in python_files)
    required = (["pytest"] if has_tests else []) + ["ruff", "pyright"]
    installations = [_install_approved(name, protected_tools=required) for name in required]
    checks = []
    if has_tests:
        checks.append(run_tool("pytest", ["-q"], str(project)))
    checks.extend([run_tool("ruff", ["check", "."], str(project)), run_tool("pyright", ["."], str(project))])
    statuses = [item["status"] for item in checks]
    overall = "FAIL" if "FAIL" in statuses else ("PASS" if statuses and all(s == "PASS" for s in statuses) else "NOT VERIFIED")
    data = load()
    _record(data, "automatic_project_qa", status=overall, project_directory=str(project), tools=required,
            checks=[{"tool": item.get("tool"), "status": item["status"], "exit_code": item.get("exit_code")} for item in checks])
    save(data)
    return {"status": overall, "project_directory": str(project), "installation_root": str(HOME),
            "installations": installations, "checks": checks}
