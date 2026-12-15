"""Tests for central MCP permission and workspace controls."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from runtime_tools import register_runtime_tools


class FakeMCP:
    def __init__(self):
        self.tools = {}
    def tool(self):
        def decorate(function):
            self.tools[function.__name__] = function
            return function
        return decorate


class RuntimeToolsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.policy = self.root / "runtime" / "permissions.json"
        self.server = FakeMCP()
        register_runtime_tools(self.server, self.root, self.policy)
        self.tools = self.server.tools

    def tearDown(self):
        self.temp.cleanup()

    def test_read_and_discovery_available_by_default(self):
        (self.root / "readme.txt").write_text("hello", encoding="utf-8")
        self.assertEqual(self.tools["workspace_read_file"]("readme.txt")["content"], "hello")
        self.assertIn("commands", self.tools["discover_tools"]())

    def test_write_requires_explicit_approval(self):
        result = self.tools["workspace_write_file"]("src/a.txt", "hello")
        self.assertEqual(result["status"], "APPROVAL_REQUIRED")
        self.assertFalse((self.root / "src" / "a.txt").exists())
        self.tools["review_permission_request"](result["request"]["request_id"], "APPROVE")
        self.assertEqual(self.tools["workspace_write_file"]("src/a.txt", "hello")["status"], "WRITTEN")

    def test_command_requires_approval_and_then_runs(self):
        result = self.tools["run_project_command"]("python", ["--version"])
        self.assertEqual(result["status"], "APPROVAL_REQUIRED")
        self.tools["review_permission_request"](result["request"]["request_id"], "APPROVE")
        self.assertEqual(self.tools["run_project_command"]("python", ["--version"])["status"], "PASS")

    def test_denied_permission_stays_denied(self):
        result = self.tools["request_permission"]("browser.automation", "Need browser test")
        denied = self.tools["review_permission_request"](result["request"]["request_id"], "DENY")
        self.assertEqual(denied["status"], "DENIED")
        self.assertNotIn("browser.automation", self.tools["permission_status"]()["granted_scopes"])

    def test_path_traversal_and_protected_files_rejected(self):
        with self.assertRaises(ValueError):
            self.tools["workspace_read_file"]("../outside.txt")
        with self.assertRaises(PermissionError):
            self.tools["workspace_write_file"]("AGENTS.md", "changed")

    def test_sensitive_files_blocked(self):
        (self.root / ".env").write_text("SECRET=x", encoding="utf-8")
        with self.assertRaises(PermissionError):
            self.tools["workspace_read_file"](".env")

    def test_policy_persists(self):
        result = self.tools["request_permission"]("git.write", "Need create commit")
        self.tools["review_permission_request"](result["request"]["request_id"], "APPROVE")
        stored = json.loads(self.policy.read_text(encoding="utf-8"))
        self.assertIn("git.write", stored["grants"])

    def test_unknown_scope_rejected(self):
        with self.assertRaises(ValueError):
            self.tools["request_permission"]("root.admin", "Need admin")


if __name__ == "__main__":
    unittest.main()
