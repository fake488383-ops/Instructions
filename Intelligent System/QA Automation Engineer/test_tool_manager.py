import json
import tempfile
import unittest
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

TOOL_MANAGER_ROOT = Path(__file__).resolve().parents[1] / "Tool Manager"
if str(TOOL_MANAGER_ROOT) not in sys.path:
    sys.path.insert(0, str(TOOL_MANAGER_ROOT))

import tool_manager


class ToolManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.home = Path(self.temp.name) / "tool-manager"
        self.state = self.home / "installed_tools.json"
        self.venv = self.home / "venv"
        self.patches = [patch.object(tool_manager, "HOME", self.home),
                        patch.object(tool_manager, "STATE", self.state),
                        patch.object(tool_manager, "VENV", self.venv)]
        for item in self.patches:
            item.start()

    def tearDown(self):
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def test_catalog_and_installed_limit_are_bounded(self):
        result = tool_manager.list_tools()
        self.assertLessEqual(result["catalog_count"], result["max_catalog_entries"])
        self.assertEqual(result["max_installed_tools"], 250)
        self.assertTrue({"pytest", "ruff", "pyright"}.issubset(result["catalog"]))

    def test_install_plan_does_not_install(self):
        plan = tool_manager.plan_install("pytest")
        self.assertEqual(plan["status"], "APPROVAL_REQUIRED")
        self.assertFalse(self.venv.exists())

    def test_manual_install_requires_approval_and_valid_token(self):
        plan = tool_manager.plan_install("pytest")
        with self.assertRaises(PermissionError):
            tool_manager.install_tool("pytest", plan["approval_token"], False)
        with self.assertRaises(PermissionError):
            tool_manager.install_tool("pytest", "invalid", True)

    def test_unknown_packages_are_rejected(self):
        with self.assertRaises(ValueError):
            tool_manager.plan_install("unapproved-package")

    def test_reuse_does_not_install_again_and_registers_existing_tool(self):
        data = tool_manager.load()
        tool_manager.save(data)
        with patch.object(tool_manager, "check_tool", return_value={"verified": True, "version": "8.0"}), \
             patch.object(tool_manager, "_create_environment", side_effect=AssertionError("must reuse")):
            result = tool_manager._install_approved("pytest")
        self.assertEqual(result["status"], "ALREADY_INSTALLED")
        self.assertIn("pytest", tool_manager.load()["tools"])

    def test_cleanup_is_dry_run_by_default_and_preserves_recent_or_pinned_tools(self):
        stale = (datetime.now(timezone.utc) - timedelta(days=60)).isoformat()
        recent = datetime.now(timezone.utc).isoformat()
        tool_manager.save({"schema_version": 1, "pending": {}, "history": [], "tools": {
            "pytest": {"installed_at": stale}, "ruff": {"installed_at": recent},
            "pyright": {"installed_at": stale, "pinned": True}}})
        with patch.object(tool_manager, "python_exe", return_value=self.venv / "python"):
            preview = tool_manager.cleanup_unused_tools()
        self.assertTrue(preview["dry_run"])
        self.assertEqual(preview["eligible"], ["pytest"])
        self.assertIn("pytest", tool_manager.load()["tools"])

    def test_cleanup_removes_only_stale_managed_inventory_after_uninstall(self):
        stale = (datetime.now(timezone.utc) - timedelta(days=60)).isoformat()
        tool_manager.save({"schema_version": 1, "pending": {}, "history": [], "tools": {
            "pytest": {"installed_at": stale}, "ruff": {"installed_at": stale, "pinned": True}}})
        with patch.object(tool_manager, "python_exe", return_value=self.venv / "python"), \
             patch.object(tool_manager, "run", return_value=type("Result", (), {"returncode": 0, "stdout": "", "stderr": ""})()):
            result = tool_manager.cleanup_unused_tools(apply=True)
        self.assertEqual(result["removed"], ["pytest"])
        self.assertNotIn("pytest", tool_manager.load()["tools"])
        self.assertIn("ruff", tool_manager.load()["tools"])

    def test_non_python_project_does_not_install_tools(self):
        with tempfile.TemporaryDirectory() as project:
            result = tool_manager.auto_test_project(project)
        self.assertEqual(result["status"], "NOT_APPLICABLE")
        self.assertEqual(result["installations"], [])

    def test_auto_qa_reuses_and_runs_only_applicable_allowlisted_tools(self):
        with tempfile.TemporaryDirectory() as project:
            root = Path(project)
            (root / "app.py").write_text("print('hello')", encoding="utf-8")
            (root / "test_app.py").write_text("def test_ok(): pass", encoding="utf-8")
            installed, executed = [], []
            def fake_install(name, protected_tools=None):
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


    def test_detects_qt_cpp_and_web_stack_without_installing(self):
        with tempfile.TemporaryDirectory() as project:
            root = Path(project)
            (root / "CMakeLists.txt").write_text("find_package(Qt6 REQUIRED)", encoding="utf-8")
            (root / "main.cpp").write_text("int main() {}", encoding="utf-8")
            (root / "index.html").write_text("<html></html>", encoding="utf-8")
            profile = tool_manager.detect_project_technologies(project)
            plan = tool_manager.plan_project_tools(project)
        self.assertIn("cpp", profile["technologies"])
        self.assertIn("web", profile["technologies"])
        self.assertIn("Qt6", profile["markers"])
        self.assertIn("CMake", plan["host_managed_tools"])
        self.assertFalse(plan["install_performed"])
        self.assertFalse(self.venv.exists())

    def test_tool_health_and_learning_are_read_only(self):
        tool_manager.save({"schema_version": 1, "pending": {}, "history": [
            {"action": "run", "name": "ruff", "status": "FAIL"}], "tools": {}})
        health = tool_manager.tool_health_report()
        learning = tool_manager.learning_summary()
        self.assertEqual(health["status"], "PASS")
        self.assertEqual(learning["failure_counts"]["ruff"], 1)

    def test_recovery_guidance_only_reports_observed_failures(self):
        guidance = tool_manager.recovery_guidance({"checks": [
            {"tool": "ruff", "status": "FAIL", "exit_code": 1}]})
        self.assertEqual(guidance["status"], "RECOVERY_REQUIRED")
        self.assertEqual(guidance["failed_checks"][0]["tool"], "ruff")


if __name__ == "__main__":
    unittest.main()
