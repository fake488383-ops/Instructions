"""Allowlist-only subprocess execution. Empty allowlist means no commands can run."""
from __future__ import annotations
import subprocess
from pathlib import Path

class SafeRunner:
    def __init__(self, allowed_commands: dict[str, list[str]] | None = None,
                 workspace_root: str | Path | None = None,
                 timeout_seconds: int = 300, max_output_chars: int = 20000):
        self.allowed_commands = allowed_commands or {}
        self.workspace_root = Path(workspace_root or Path.cwd()).resolve()
        self.timeout_seconds = max(1, min(int(timeout_seconds), 3600))
        self.max_output_chars = max(1000, min(int(max_output_chars), 200000))

    def run(self, command_id: str, args: list[str] | None = None,
            cwd: str | Path | None = None) -> dict:
        if command_id not in self.allowed_commands:
            raise PermissionError(f"Command is not allowlisted: {command_id}")
        if args:
            raise PermissionError("Additional command arguments are disabled; define a reviewed fixed argv entry instead.")
        argv = self.allowed_commands[command_id]
        if not isinstance(argv, list) or not argv:
            raise ValueError("Allowlisted command must be a non-empty argv list")
        if any(not isinstance(arg, str) or "\\x00" in arg for arg in argv):
            raise ValueError("Allowlisted argv contains an invalid argument")
        working_dir = Path(cwd or self.workspace_root).resolve()
        if not working_dir.is_relative_to(self.workspace_root):
            raise PermissionError("Working directory must remain inside the authorized workspace")
        try:
            completed = subprocess.run(list(argv), cwd=working_dir, shell=False,
                                       capture_output=True, text=True,
                                       timeout=self.timeout_seconds, check=False)
            stdout, stderr = completed.stdout, completed.stderr
            truncated = len(stdout) > self.max_output_chars or len(stderr) > self.max_output_chars
            return {"command_id": command_id, "argv": list(argv),
                    "exit_status": completed.returncode,
                    "stdout": stdout[:self.max_output_chars],
                    "stderr": stderr[:self.max_output_chars],
                    "output_truncated": truncated, "timed_out": False}
        except subprocess.TimeoutExpired as exc:
            return {"command_id": command_id, "argv": list(argv),
                    "exit_status": None, "stdout": str(exc.stdout or "")[:self.max_output_chars],
                    "stderr": str(exc.stderr or "")[:self.max_output_chars],
                    "output_truncated": True, "timed_out": True}
