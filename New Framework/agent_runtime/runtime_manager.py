"""Runtime and configuration checks; deliberately does not dispatch AI sessions."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


class RuntimeManager:
    def __init__(self, framework_dir: Path, project_root: Path | None = None):
        self.framework_dir = framework_dir.resolve()
        self.project_root = (project_root or Path.cwd()).resolve()
        self.config_path = self.framework_dir / "config" / "framework.json"

    def load_config(self) -> dict[str, Any]:
        with self.config_path.open("r", encoding="utf-8") as handle:
            config = json.load(handle)
        if config.get("schema_version") != 1:
            raise ValueError("Unsupported framework config schema_version")
        commands = config.get("project_test_commands", [])
        if not isinstance(commands, list) or any(
            not isinstance(command, list)
            or not command
            or any(not isinstance(part, str) or not part for part in command)
            for command in commands
        ):
            raise ValueError("project_test_commands must be a list of non-empty argument arrays")
        timeout = config.get("test_timeout_seconds", 900)
        if not isinstance(timeout, int) or timeout < 1:
            raise ValueError("test_timeout_seconds must be a positive integer")
        return config

    def check(self) -> dict[str, Any]:
        checks: list[dict[str, Any]] = []

        def add(name: str, ok: bool, detail: str) -> None:
            checks.append({"name": name, "status": "PASS" if ok else "FAIL", "detail": detail})

        add("python_version", sys.version_info >= (3, 10), sys.version.split()[0])
        add("project_root", self.project_root.is_dir(), str(self.project_root))
        add("root_agent_instructions", (self.project_root / "AGENTS.md").is_file(),
            "AGENTS.md found" if (self.project_root / "AGENTS.md").is_file() else "Root AGENTS.md missing")
        add("framework_instructions", (self.framework_dir / "AGENTS.md").is_file(),
            "New Framework/AGENTS.md found" if (self.framework_dir / "AGENTS.md").is_file() else "Framework instructions missing")

        try:
            config = self.load_config()
            add("configuration", True, "Configuration schema and command arrays are valid")
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            config = {}
            add("configuration", False, str(exc))

        state_dir = self.framework_dir / config.get("state_dir", ".runtime")
        try:
            state_dir.mkdir(parents=True, exist_ok=True)
            probe = state_dir / ".write_check"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink()
            add("runtime_state_storage", True, str(state_dir))
        except OSError as exc:
            add("runtime_state_storage", False, str(exc))

        failed = [item for item in checks if item["status"] != "PASS"]
        return {
            "status": "READY" if not failed else "BLOCKED",
            "agent_host": config.get("agent_host", "native"),
            "execution_model": "Active coding agent uses its own native tools; no AI-session dispatch API is assumed.",
            "checks": checks,
        }
