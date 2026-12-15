"""Controlled workspace and execution tools for the central MCP server."""
from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

MAX_READ_BYTES = 1_000_000
MAX_WRITE_BYTES = 1_000_000
MAX_OUTPUT_CHARS = 20_000
DEFAULT_COMMANDS = {"python", "python3", "pytest", "git", "cmake", "ctest", "node", "npm", "npx", "ruff", "pyright", "dotnet", "msbuild"}
BLOCKED_GIT_ARGS = {"reset", "clean", "push", "filter-branch", "update-ref", "rebase"}
PROTECTED_RELATIVE_PATHS = {
    "AGENTS.md",
    "Intelligent System/README.md",
}
SENSITIVE_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}


def register_runtime_tools(mcp: Any, repository_root: Path) -> None:
    """Register tools whose access is constrained to the configured repository."""
    root = repository_root.resolve()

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

    @mcp.tool()
    def workspace_overview() -> dict[str, Any]:
        """Show repository root and a compact top-level inventory."""
        entries = []
        for item in sorted(root.iterdir(), key=lambda p: p.name.lower()):
            if item.name == ".git":
                continue
            entries.append({"name": item.name, "type": "directory" if item.is_dir() else "file"})
        return {"repository_root": str(root), "entries": entries}

    @mcp.tool()
    def workspace_list_files(path: str = ".", max_entries: int = 300) -> dict[str, Any]:
        """List files under a repository-relative directory; never follows paths outside the root."""
        if max_entries < 1 or max_entries > 1000:
            raise ValueError("max_entries must be between 1 and 1000.")
        target = resolve_path(path)
        if not target.is_dir():
            raise NotADirectoryError(path)
        results = []
        for item in sorted(target.rglob("*"), key=lambda p: p.as_posix().lower()):
            if ".git" in item.parts or any(part in {".venv", "__pycache__", "node_modules"} for part in item.parts):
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
        """Create or replace a UTF-8 text file inside the repository, excluding protected files."""
        target = resolve_path(path)
        rel = ensure_non_sensitive(target)
        if rel in PROTECTED_RELATIVE_PATHS:
            raise PermissionError(f"Protected file cannot be changed through MCP: {rel}")
        if len(content.encode("utf-8")) > MAX_WRITE_BYTES:
            raise ValueError("Content exceeds the one-megabyte write limit.")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        return {"status": "WRITTEN", "path": rel, "bytes": target.stat().st_size}

    @mcp.tool()
    def discover_tools(names: list[str] | None = None) -> dict[str, Any]:
        """Discover approved command-line tools and selected Python modules on this host."""
        requested = names or sorted(DEFAULT_COMMANDS)
        commands = {}
        for name in requested:
            if not re.fullmatch(r"[A-Za-z0-9_.+-]{1,80}", name):
                commands[name] = {"available": False, "reason": "Invalid tool name"}
                continue
            found = shutil.which(name)
            commands[name] = {"available": bool(found), "path": found}
        modules = {}
        for module in ("pytest", "ruff", "mypy", "playwright", "fastapi", "mcp"):
            modules[module] = importlib.util.find_spec(module) is not None
        return {"commands": commands, "python_modules": modules}

    @mcp.tool()
    def run_project_command(command: str, args: list[str] | None = None, cwd: str = ".", timeout_seconds: int = 60) -> dict[str, Any]:
        """Run an allowlisted command in the repository; requires explicit local execution enablement."""
        if Path(command).name != command or "/" in command or "\\\\" in command:
            raise PermissionError("Pass a command name from PATH, not an executable path.")
        executable = Path(command).name.lower()
        if executable not in DEFAULT_COMMANDS:
            raise PermissionError(f"Command is not in the built-in allowlist: {executable}")
        if os.environ.get("INTELLIGENT_SYSTEM_EXECUTION_ENABLED", "").lower() != "true":
            raise PermissionError("Execution is disabled. A repository owner must set INTELLIGENT_SYSTEM_EXECUTION_ENABLED=true.")
        argv = [str(value) for value in (args or [])]
        if executable == "git" and any(value.lower() in BLOCKED_GIT_ARGS for value in argv):
            raise PermissionError("This Git operation is blocked by the MCP safety policy.")
        if any("\x00" in value for value in argv):
            raise ValueError("Command arguments cannot contain NUL bytes.")
        working_dir = resolve_path(cwd)
        if not working_dir.is_dir():
            raise NotADirectoryError(cwd)
        if timeout_seconds < 1 or timeout_seconds > 120:
            raise ValueError("timeout_seconds must be between 1 and 120.")
        resolved_executable = shutil.which(command)
        if not resolved_executable:
            raise FileNotFoundError(f"Command not found on PATH: {command}")
        completed = subprocess.run(
            [resolved_executable, *argv],
            cwd=working_dir,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_seconds,
            shell=False,
            check=False,
        )
        return {
            "command": [resolved_executable, *argv],
            "cwd": str(working_dir),
            "return_code": completed.returncode,
            "status": "PASS" if completed.returncode == 0 else "FAIL",
            "stdout": completed.stdout[-MAX_OUTPUT_CHARS:],
            "stderr": completed.stderr[-MAX_OUTPUT_CHARS:],
            "timed_out": False,
        }
