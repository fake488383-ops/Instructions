"""Isolated allowlisted tool installer and launcher."""
from __future__ import annotations
import json, os, subprocess, sys, uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = Path(os.environ.get("INTELLIGENT_SYSTEM_DATA", ROOT / "data")).resolve()
HOME = DATA / "tool-manager"
VENV = HOME / "venv"
STATE = HOME / "installed_tools.json"
MAX_TOOLS = 150
MAX_TIMEOUT = 300
CATALOG = {
    "pytest": {"package": "pytest>=8,<9", "module": "pytest", "command": "pytest"},
    "ruff": {"package": "ruff>=0.8,<1", "module": "ruff", "command": "ruff"},
    "coverage": {"package": "coverage>=7,<8", "module": "coverage", "command": "coverage"},
    "httpx": {"package": "httpx>=0.27,<1", "module": "httpx", "command": ""},
    "requests": {"package": "requests>=2.31,<3", "module": "requests", "command": ""},
}
def now():
    return datetime.now(timezone.utc).isoformat()
def load():
    if not STATE.exists(): return {"schema_version": 1, "tools": {}, "history": [], "pending": {}}
    d = json.loads(STATE.read_text(encoding="utf-8"))
    if d.get("schema_version") != 1 or not isinstance(d.get("tools"), dict):
        raise ValueError("Invalid tool inventory")
    d.setdefault("pending", {}); d.setdefault("history", [])
    return d
def save(d):
    HOME.mkdir(parents=True, exist_ok=True)
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, indent=2), encoding="utf-8")
    tmp.replace(STATE)
def python_exe():
    return VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
def exe(name):
    return VENV / ("Scripts" if os.name == "nt" else "bin") / (name + (".exe" if os.name == "nt" else ""))
def run(args, timeout=60, cwd=None):
    return subprocess.run(args, capture_output=True, text=True, shell=False, timeout=timeout, cwd=cwd)
def list_tools():
    return {"catalog": CATALOG, "catalog_count": len(CATALOG), "max_catalog_entries": MAX_TOOLS,
            "installed": load()["tools"], "environment": str(VENV)}
def check_tool(name):
    if name not in CATALOG: raise ValueError("Tool is not in the approved catalog")
    if not python_exe().is_file():
        return {"name": name, "installed": False, "verified": False, "detail": "Isolated environment not created"}
    m = CATALOG[name]["module"]
    r = run([str(python_exe()), "-c", f"import {m}; print(getattr({m}, '__version__', 'installed'))"])
    if r.returncode: return {"name": name, "installed": False, "verified": False, "detail": r.stderr[-2000:]}
    cmd = CATALOG[name]["command"]
    exists = bool(exe(cmd).is_file()) if cmd else True
    return {"name": name, "installed": True, "verified": exists, "version": r.stdout.strip(),
            "command": str(exe(cmd)) if cmd else None}
def plan_install(name):
    if name not in CATALOG: raise ValueError("Tool is not in the approved catalog")
    if check_tool(name)["verified"]:
        return {"status": "ALREADY_INSTALLED", "name": name}
    token = str(uuid.uuid4())
    d = load(); d["pending"][token] = {"name": name, "created_at": now()}; save(d)
    return {"status": "APPROVAL_REQUIRED", "name": name, "package": CATALOG[name]["package"],
            "approval_token": token, "environment": str(VENV),
            "impact": "Installs only into the dedicated Intelligent System virtual environment.",
            "next_step": "Get explicit user approval, then call install_tool with this token."}
def install_tool(name, approval_token, user_approved=False):
    if name not in CATALOG: raise ValueError("Tool is not in the approved catalog")
    if user_approved is not True: raise PermissionError("Explicit user approval is required")
    d = load(); pending = d["pending"].get(approval_token)
    if not pending or pending["name"] != name: raise PermissionError("Invalid or mismatched approval token")
    if not VENV.exists():
        HOME.mkdir(parents=True, exist_ok=True)
        v = run([sys.executable, "-m", "venv", str(VENV)], timeout=120)
        if v.returncode: raise RuntimeError((v.stderr or v.stdout)[-4000:])
    py = python_exe()
    if not py.is_file(): raise RuntimeError("Virtual environment Python executable missing")
    r = run([str(py), "-m", "pip", "install", "--disable-pip-version-check", CATALOG[name]["package"]], timeout=MAX_TIMEOUT)
    if r.returncode: raise RuntimeError((r.stderr or r.stdout)[-5000:])
    check = check_tool(name)
    if not check["verified"]: raise RuntimeError("Install verification failed: " + str(check))
    d = load(); d["tools"][name] = {"package": CATALOG[name]["package"], "installed_at": now(),
                                    "verified": True, "version": check["version"]}
    d["history"].append({"action": "install", "name": name, "at": now(), "status": "PASS"})
    d["pending"].pop(approval_token, None); save(d)
    return {"status": "PASS", "name": name, "verification": check, "installer_output": r.stdout[-2500:]}
def run_tool(name, arguments=None, working_directory=None, timeout_seconds=120):
    if name not in CATALOG or not CATALOG[name]["command"]:
        raise ValueError("Tool has no approved CLI command")
    if not check_tool(name)["verified"]: raise RuntimeError("Install and verify this tool first")
    args = arguments or []
    if not isinstance(args, list) or any(not isinstance(x, str) for x in args):
        raise ValueError("arguments must be a list of strings")
    cwd = Path(working_directory).resolve() if working_directory else Path.cwd().resolve()
    if not cwd.is_dir(): raise ValueError("Working directory must exist")
    timeout = max(1, min(int(timeout_seconds), MAX_TIMEOUT))
    command = [str(exe(CATALOG[name]["command"])), *args]
    try:
        r = run(command, timeout=timeout, cwd=str(cwd))
        return {"status": "PASS" if r.returncode == 0 else "FAIL", "tool": name,
                "command": command, "working_directory": str(cwd), "exit_code": r.returncode,
                "stdout": r.stdout[-10000:], "stderr": r.stderr[-10000:]}
    except subprocess.TimeoutExpired:
        return {"status": "FAIL", "tool": name, "command": command,
                "detail": f"Timed out after {timeout} seconds"}
