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
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()
        self.temp.cleanup()

    def test_catalog_is_bounded_and_visible(self):
        result = tool_manager.list_tools()
        self.assertLessEqual(result["catalog_count"], result["max_catalog_entries"])
        self.assertIn("pytest", result["catalog"])

    def test_plan_requires_approval_and_does_not_install(self):
        plan = tool_manager.plan_install("pytest")
        self.assertEqual(plan["status"], "APPROVAL_REQUIRED")
        self.assertFalse(self.venv.exists())
        self.assertIn(plan["approval_token"], tool_manager.load()["pending"])

    def test_install_rejects_missing_user_approval(self):
        plan = tool_manager.plan_install("pytest")
        with self.assertRaises(PermissionError):
            tool_manager.install_tool("pytest", plan["approval_token"], False)

    def test_install_rejects_invalid_token(self):
        with self.assertRaises(PermissionError):
            tool_manager.install_tool("pytest", "not-a-valid-token", True)

    def test_unknown_packages_are_rejected(self):
        with self.assertRaises(ValueError):
            tool_manager.plan_install("unapproved-package")
        with self.assertRaises(ValueError):
            tool_manager.check_tool("unapproved-package")


if __name__ == "__main__":
    unittest.main()
