"""Run framework self-tests and explicitly configured or safe auto-detected tests."""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


class TestManager:
    def __init__(self, framework_dir: Path, project_root: Path, config: dict[str, Any]):
        self.framework_dir = framework_dir.resolve()
        self.project_root = project_root.resolve()
        self.config = config

    def _run(self, name: str, command: list[str], cwd: Path) -> dict[str, Any]:
        started = time.monotonic()
        try:
            completed = subprocess.run(
                command,
                cwd=str(cwd),
                capture_output=True,
                text=True,
                timeout=self.config.get("test_timeout_seconds", 900),
                check=False,
            )
            duration = round(time.monotonic() - started, 3)
            output = (completed.stdout + "\n" + completed.stderr).strip()
            return {
                "name": name,
                "command": command,
                "exit_code": completed.returncode,
                "duration_seconds": duration,
                "status": "PASS" if completed.returncode == 0 else "FAIL",
                "output": output[-12000:],
            }
        except subprocess.TimeoutExpired as exc:
            return {
                "name": name, "command": command, "exit_code": None,
                "duration_seconds": round(time.monotonic() - started, 3),
                "status": "FAIL", "output": f"Timed out: {exc}",
            }
        except OSError as exc:
            return {
                "name": name, "command": command, "exit_code": None,
                "duration_seconds": round(time.monotonic() - started, 3),
                "status": "BLOCKED", "output": str(exc),
            }

    def _detect_commands(self) -> list[tuple[str, list[str]]]:
        configured = self.config.get("project_test_commands", [])
        if configured:
            return [(f"configured_project_test_{i + 1}", command) for i, command in enumerate(configured)]
        if not self.config.get("auto_detect_tests", True):
            return []

        found: list[tuple[str, list[str]]] = []
        package_json = self.project_root / "package.json"
        if package_json.is_file() and shutil.which("npm"):
            try:
                package = json.loads(package_json.read_text(encoding="utf-8"))
                if package.get("scripts", {}).get("test"):
                    found.append(("npm_test", ["npm", "test"]))
            except (OSError, json.JSONDecodeError):
                pass

        if (self.project_root / "pyproject.toml").is_file() and importlib.util.find_spec("pytest"):
            found.append(("python_pytest", [sys.executable, "-m", "pytest", "-q"]))
        elif (self.project_root / "tests").is_dir():
            found.append(("python_unittest", [sys.executable, "-m", "unittest", "discover", "-s", "tests"]))

        for build_dir in (self.project_root / "build", self.project_root / "out" / "build"):
            if (build_dir / "CTestTestfile.cmake").is_file() and shutil.which("ctest"):
                found.append(("cmake_ctest", ["ctest", "--test-dir", str(build_dir), "--output-on-failure"]))
                break
        return found

    def verify(self) -> dict[str, Any]:
        self_test_command = [
            sys.executable, "-m", "unittest", "discover",
            "-s", str(self.framework_dir / "tests"), "-p", "test_*.py",
        ]
        self_test = self._run("framework_self_tests", self_test_command, self.project_root)
        project_commands = self._detect_commands()
        project_results = [
            self._run(name, command, self.project_root)
            for name, command in project_commands
        ]

        if self_test["status"] != "PASS" or any(x["status"] in ("FAIL", "BLOCKED") for x in project_results):
            status = "FAIL" if self_test["status"] == "FAIL" or any(x["status"] == "FAIL" for x in project_results) else "BLOCKED"
        elif not project_results and self.config.get("require_project_tests_to_complete", True):
            status = "NOT CONFIGURED"
        else:
            status = "PASS"

        return {
            "status": status,
            "framework_self_test": self_test,
            "project_tests": project_results,
            "project_test_discovery": "FOUND" if project_results else "NOT CONFIGURED",
        }
