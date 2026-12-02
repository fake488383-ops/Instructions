"""Allowlist-only subprocess execution. Empty allowlist means no commands can run."""
from __future__ import annotations
import subprocess
from pathlib import Path

class SafeRunner:
    def __init__(self, allowed_commands: dict[str, list[str]] | None = None, timeout_seconds: int = 300):
        self.allowed_commands = allowed_commands or {}
        self.timeout_seconds = max(1, min(int(timeout_seconds), 3600))

    def run(self, command_id: str, args: list[str] | None = None, cwd: str | Path | None = None) -> dict:
        if command_id not in self.allowed_commands:
            raise PermissionError(f"Command is not allowlisted: {command_id}")
        executable = self.allowed_commands[command_id]
        if not executable or not isinstance(executable, list):
            raise ValueError("Allowlisted command must be a non-empty argv list")
        argv = [*executable, *(args or [])]
        if any(not isinstance(arg, str) or "\x00" in arg for arg in argv):
            raise ValueError("Arguments must be valid strings")
        completed = subprocess.run(argv, cwd=cwd, shell=False, capture_output=True,
                                   text=True, timeout=self.timeout_seconds, check=False)
        return {"command_id": command_id, "argv": argv, "exit_status": completed.returncode,
                "stdout": completed.stdout, "stderr": completed.stderr}
