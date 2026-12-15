"""Universal, permission-governed tools for the central MCP server.

The MCP server is a tool gateway, not an AI planner. Compatible MCP clients
connect directly; no per-agent adapter is required.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MAX_READ_BYTES = 1_000_000
MAX_WRITE_BYTES = 1_000_000
MAX_OUTPUT_CHARS = 20_000
DEFAULT_COMMANDS = {"python", "python3", "pytest", "git", "cmake", "ctest", "node", "npm", "ruff", "pyright"}
BLOCKED_GIT_ARGS = {"reset", "clean", "push", "filter-branch", "update-ref", "rebase"}
PROTECTED_RELATIVE_PATHS = {"AGENTS.md", "agent.py", "Intelligent Agent/README.md", "Intelligent Agent/Intelligent Engine/README.md", "Intelligent Agent/MCP Server/README.md"}
SENSITIVE_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}
SCOPES = {
    "workspace.read", "workspace.write", "command.execute", "tools.discover",
    "dependencies.install", "git.write", "process.manage", "environment.read",
    "browser.automation", "logs.read", "qa.execute",
}
AUTO_GRANTED = {"workspace.read", "workspace.write", "command.execute", "tools.discover", "logs.read", "qa.execute"}
DESTRUCTIVE_SCOPES = {"dependencies.install", "git.write", "process.manage", "environment.read", "browser.automation"}


def register_runtime_tools(mcp: Any, repository_root: Path, policy_path: Path | None = None) -> None:
    """Register universal MCP tools with explicit, auditable permission grants."""
    root = repository_root.resolve()
    policy_file = policy_path or (root / "Intelligent Agent" / "MCP Server" / "runtime" / "permissions.json")
    policy_file.parent.mkdir(parents=True, exist_ok=True)

    def load_policy() -> dict[str, Any]:
        try:
            value = json.loads(policy_file.read_text(encoding="utf-8"))
            if isinstance(value, dict):
                value.setdefault("grants", [])
                value.setdefault("requests", [])
                return value
        except (OSError, ValueError, TypeError):
            pass
        return {"grants": sorted(AUTO_GRANTED), "requests": []}

    policy = load_policy()

    def refresh_policy() -> None:
        latest = load_policy()
        policy.clear()
        policy.update(latest)
        for scope in AUTO_GRANTED:
            if scope not in policy["grants"]:
                policy["grants"].append(scope)

    for scope in AUTO_GRANTED:
        if scope not in policy["grants"]:
            policy["grants"].append(scope)

    def save_policy() -> None:
        temporary = policy_file.with_suffix(".tmp")
        temporary.write_text(json.dumps(policy, indent=2) + "\n", encoding="utf-8")
        os.replace(temporary, policy_file)

    def resolve_path(relative_path: str) -> Path:
        candidate = (root / relative_path).resolve()
        if not candidate.is_relative_to(root):
            raise ValueError("Path is outside the configured repository root.")
        return candidate

    def relative_name(path: Path) -> str:
        return path.resolve().relative_to(root).as_posix()

    def ensure_non_sensitive(path: Path) -> str:
        rel = relative_name(path)
        parts = Path(rel).parts
        if ".git" in parts or any(part in SENSITIVE_NAMES or part.endswith((".pem", ".key")) for part in parts):
            raise PermissionError("Git internals and sensitive credential files are not accessible through MCP workspace tools.")
        return rel

    def require(scope: str, details: str) -> dict[str, Any] | None:
        refresh_policy()
        if scope in policy["grants"]:
            return None
        pending = next((item for item in policy["requests"] if item["scope"] == scope and item["status"] == "PENDING"), None)
        if pending is None:
            pending = {
                "request_id": f"perm-{len(policy['requests']) + 1:06d}",
                "scope": scope, "details": details[:1000], "status": "PENDING",
                "requested_at": datetime.now(timezone.utc).isoformat(),
            }
            policy["requests"].append(pending)
            save_policy()
        return {"status": "APPROVAL_REQUIRED", "request": pending,
                "message": "User approval required. No protected action was executed."}

    @mcp.tool()
    def permission_status() -> dict[str, Any]:
        """Show granted scopes and pending user approvals."""
        refresh_policy()
        return {"granted_scopes": sorted(policy["grants"]),
                "available_scopes": sorted(SCOPES),
                "pending_requests": [r for r in policy["requests"] if r["status"] == "PENDING"]}

    @mcp.tool()
    def request_permission(scope: str, details: str, agent_name: str = "MCP client") -> dict[str, Any]:
        """Request a missing permission; the user must explicitly approve it."""
        if scope not in SCOPES:
            raise ValueError("Unknown permission scope. Allowed: " + ", ".join(sorted(SCOPES)))
        if not details.strip():
            raise ValueError("Explain why this permission is needed.")
        result = require(scope, f"{agent_name}: {details}")
        return result or {"status": "ALREADY_GRANTED", "scope": scope}

    @mcp.tool()
    def workspace_overview() -> dict[str, Any]:
        """Show repository root and compact top-level inventory without secret names."""
        entries = [{"name": p.name, "type": "directory" if p.is_dir() else "file"}
                   for p in sorted(root.iterdir(), key=lambda p: p.name.lower())
                   if p.name != ".git" and p.name not in SENSITIVE_NAMES and not p.name.endswith((".pem", ".key"))]
        return {"repository_root": str(root), "entries": entries}

    @mcp.tool()
    def workspace_list_files(path: str = ".", max_entries: int = 300) -> dict[str, Any]:
        """List repository files and folders without escaping the workspace."""
        if max_entries < 1 or max_entries > 1000:
            raise ValueError("max_entries must be between 1 and 1000.")
        target = resolve_path(path)
        if not target.is_dir():
            raise NotADirectoryError(path)
        results = []
        for item in sorted(target.rglob("*"), key=lambda p: p.as_posix().lower()):
            if ".git" in item.parts or any(part in {".venv", "__pycache__", "node_modules"} for part in item.parts):
                continue
            if any(part in SENSITIVE_NAMES or part.endswith((".pem", ".key")) for part in item.relative_to(root).parts):
                continue
            if len(results) >= max_entries:
                break
            results.append({"path": relative_name(item), "type": "directory" if item.is_dir() else "file"})
        return {"path": path, "entries": results, "truncated": len(results) >= max_entries}

    @mcp.tool()
    def workspace_read_file(path: str) -> dict[str, Any]:
        """Read a UTF-8 text file inside the repository, up to one megabyte."""
        target = resolve_path(path)
        if not target.is_file():
            raise FileNotFoundError(path)
        ensure_non_sensitive(target)
        if target.stat().st_size > MAX_READ_BYTES:
            raise ValueError("File exceeds the one-megabyte read limit.")
        try:
            content = target.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError("Only UTF-8 text files can be read by this tool.") from exc
        return {"path": relative_name(target), "content": content, "bytes": target.stat().st_size}

    @mcp.tool()
    def workspace_write_file(path: str, content: str) -> dict[str, Any]:
        """Write a repository file only after workspace.write is granted."""
        target = resolve_path(path)
        rel = ensure_non_sensitive(target)
        if rel in PROTECTED_RELATIVE_PATHS:
            raise PermissionError(f"Protected file cannot be changed through MCP: {rel}")
        if len(content.encode("utf-8")) > MAX_WRITE_BYTES:
            raise ValueError("Content exceeds the one-megabyte write limit.")
        approval = require("workspace.write", f"Write file: {rel}")
        if approval:
            return approval
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        return {"status": "WRITTEN", "path": rel, "bytes": target.stat().st_size}

    @mcp.tool()
    def discover_tools(names: list[str] | None = None) -> dict[str, Any]:
        """Discover available CLI tools and selected Python modules."""
        requested = names or sorted(DEFAULT_COMMANDS)
        approval = require("tools.discover", "Discover installed CLI tools and Python modules")
        if approval:
            return approval
        commands = {}
        for name in requested:
            if not re.fullmatch(r"[A-Za-z0-9_.+-]{1,80}", name):
                commands[name] = {"available": False, "reason": "Invalid tool name"}
            else:
                found = shutil.which(name)
                commands[name] = {"available": bool(found), "path": found}
        modules = {module: importlib.util.find_spec(module) is not None
                   for module in ("pytest", "ruff", "mypy", "playwright", "fastapi", "mcp")}
        return {"commands": commands, "python_modules": modules}

    @mcp.tool()
    def run_project_command(command: str, args: list[str] | None = None, cwd: str = ".", timeout_seconds: int = 60) -> dict[str, Any]:
        """Run only narrowly profiled project checks; arbitrary code and shell commands are blocked."""
        if Path(command).name != command or "/" in command or "\\" in command:
            raise PermissionError("Pass a command name from PATH, not an executable path.")
        executable = command.lower()
        argv = [str(value) for value in (args or [])]
        if any("\\x00" in value for value in argv):
            raise ValueError("Command arguments cannot contain NUL bytes.")
        if timeout_seconds < 1 or timeout_seconds > 120:
            raise ValueError("timeout_seconds must be between 1 and 120.")
        working_dir = resolve_path(cwd)
        if not working_dir.is_dir():
            raise NotADirectoryError(cwd)

        def safe_relative_argument(value: str) -> bool:
            if value.startswith("-"):
                return False
            candidate = (working_dir / value).resolve()
            return candidate.is_relative_to(root) and candidate.exists()

        allowed = False
        if executable in {"python", "python3"}:
            allowed = argv in (["--version"], ["-V"])
        elif executable in {"node", "npm", "cmake"}:
            allowed = argv in (["--version"], ["-v"], ["-V"])
        elif executable == "git":
            allowed = (argv in (["status"], ["status", "--short"], ["diff", "--check"],
                ["diff", "--stat"], ["branch", "--show-current"])
                or (len(argv) == 3 and argv[:2] == ["log", "-n"] and argv[2].isdigit()
                    and 1 <= int(argv[2]) <= 50))
        elif executable == "pytest":
            allowed = bool(argv) and all(value in {"-q", "-v", "-vv", "--maxfail=1"}
                or safe_relative_argument(value) for value in argv) and any(safe_relative_argument(value) for value in argv)
        elif executable == "ruff":
            allowed = len(argv) >= 2 and argv[0] == "check" and all(safe_relative_argument(value) for value in argv[1:])
        elif executable == "pyright":
            allowed = bool(argv) and all(safe_relative_argument(value) for value in argv)
        elif executable == "ctest":
            allowed = argv == ["--version"]
        if not allowed:
            raise PermissionError("Command profile rejected. Only version checks, read-only Git diagnostics, "
                "and workspace-contained pytest/ruff/pyright checks are permitted. Arbitrary scripts, "
                "interpreter expressions, installs, builds and shell execution are blocked.")

        approval = require("command.execute", f"Run {executable} {' '.join(argv)} in {cwd}")
        if approval:
            return approval
        resolved = shutil.which(command)
        if not resolved:
            raise FileNotFoundError(f"Command not found on PATH: {command}")
        completed = subprocess.run([resolved, *argv], cwd=working_dir, capture_output=True,
            text=True, encoding="utf-8", errors="replace", timeout=timeout_seconds,
            shell=False, check=False)
        return {"command": [resolved, *argv], "cwd": str(working_dir),
            "return_code": completed.returncode, "status": "PASS" if completed.returncode == 0 else "FAIL",
            "stdout": completed.stdout[-MAX_OUTPUT_CHARS:], "stderr": completed.stderr[-MAX_OUTPUT_CHARS:],
            "timed_out": False}
