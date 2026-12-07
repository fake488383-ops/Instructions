import importlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import tool_manager


class ToolManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.home = Path(self.temp.name) / "tool-manager"
        self.state = self.home / "installed_tools.json"
        self.venv = self.home / "venv"
        self.patches = [
            patch.object(tool_manager, "HOME", self.home),
            patch.object(tool_manager, "STATE", self.state),
            patch.object(tool_manager, "VENV", self.venv),
        ]
        for item in self.patches:
            item.start()

    def tearDown(self):
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def test_catalog_is_bounded_and_contains_expected_python_qa_tools(self):
        result = tool_manager.list_tools()
        self.assertLessEqual(result["catalog_count"], result["max_catalog_entries"])
        self.assertTrue({"pytest", "ruff", "pyright"}.issubset(result["catalog"]))

    def test_install_plan_does_not_install(self):
        plan = tool_manager.plan_install("pytest")
        self.assertEqual(plan["status"], "APPROVAL_REQUIRED")
        self.assertFalse(self.venv.exists())
        self.assertIn(plan["approval_token"], tool_manager.load()["pending"])

    def test_manual_install_rejects_missing_user_approval(self):
        plan = tool_manager.plan_install("pytest")
        with self.assertRaises(PermissionError):
            tool_manager.install_tool("pytest", plan["approval_token"], False)

    def test_manual_install_rejects_invalid_token(self):
        with self.assertRaises(PermissionError):
            tool_manager.install_tool("pytest", "not-a-valid-token", True)

    def test_unknown_packages_are_rejected(self):
        with self.assertRaises(ValueError):
            tool_manager.plan_install("unapproved-package")
        with self.assertRaises(ValueError):
            tool_manager.check_tool("unapproved-package")

    def test_environment_override_cannot_move_data_root_outside_system(self):
        external = Path(self.temp.name) / "external-data"
        try:
            with patch.dict(os.environ, {"INTELLIGENT_SYSTEM_DATA": str(external)}):
                importlib.reload(tool_manager)
                self.assertEqual(tool_manager.DATA, tool_manager.ROOT / "data")
                self.assertEqual(tool_manager.HOME, tool_manager.ROOT / "data" / "tool-manager")
        finally:
            importlib.reload(tool_manager)

    def test_non_python_project_does_not_install_tools(self):
        with tempfile.TemporaryDirectory() as project:
            result = tool_manager.auto_test_project(project)
        self.assertEqual(result["status"], "NOT_APPLICABLE")
        self.assertEqual(result["installations"], [])

    def test_auto_qa_installs_and_runs_only_applicable_allowlisted_tools(self):
        with tempfile.TemporaryDirectory() as project:
            root = Path(project)
            (root / "app.py").write_text("print('hello')", encoding="utf-8")
            (root / "test_app.py").write_text("def test_ok(): pass", encoding="utf-8")
            installed = []
            executed = []

            def fake_install(name):
                installed.append(name)
                return {"status": "PASS", "name": name}

            def fake_run(name, arguments=None, working_directory=None, timeout_seconds=120):
                executed.append(name)
                return {"status": "PASS", "tool": name, "exit_code": 0}

            with patch.object(tool_manager, "_install_approved", side_effect=fake_install), \
                 patch.object(tool_manager, "run_tool", side_effect=fake_run):
                result = tool_manager.auto_test_project(project)

        self.assertEqual(installed, ["pytest", "ruff", "pyright"])
        self.assertEqual(executed, ["pytest", "ruff", "pyright"])
        self.assertEqual(result["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
