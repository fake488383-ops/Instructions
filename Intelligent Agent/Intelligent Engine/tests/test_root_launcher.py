"""Tests for the project-root Intelligent Agent launcher."""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
LAUNCHER_PATH = REPOSITORY_ROOT / "agent.py"
SPEC = importlib.util.spec_from_file_location("project_agent_launcher", LAUNCHER_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load project-root agent.py")
LAUNCHER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LAUNCHER)


class RootLauncherTests(unittest.TestCase):
    def test_forwards_prompt_to_engine_entry_point(self):
        with patch.object(
            LAUNCHER.subprocess,
            "run",
            return_value=SimpleNamespace(returncode=0),
        ) as run:
            result = LAUNCHER.main(["Build a small feature"])

        self.assertEqual(result, 0)
        command = run.call_args.args[0]
        self.assertEqual(command[0], LAUNCHER.sys.executable)
        self.assertEqual(Path(command[1]), LAUNCHER.ENGINE_ENTRY)
        self.assertEqual(command[2:], ["Build a small feature"])
        self.assertEqual(run.call_args.kwargs["cwd"], str(LAUNCHER.ENGINE_ENTRY.parent))

    def test_returns_child_process_exit_code(self):
        with patch.object(
            LAUNCHER.subprocess,
            "run",
            return_value=SimpleNamespace(returncode=7),
        ):
            self.assertEqual(LAUNCHER.main(["task"]), 7)

    def test_missing_engine_entry_returns_error(self):
        with patch.object(LAUNCHER, "ENGINE_ENTRY", REPOSITORY_ROOT / "missing-agent.py"):
            with patch.object(LAUNCHER.sys, "stderr"):
                self.assertEqual(LAUNCHER.main(["task"]), 2)


if __name__ == "__main__":
    unittest.main()
