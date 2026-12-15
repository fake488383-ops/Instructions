"""Unit tests for the MCP workspace safety helpers."""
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
        self.server = FakeMCP()
        register_runtime_tools(self.server, self.root)

    def tearDown(self):
        self.temp.cleanup()

    def test_write_and_read_within_root(self):
        result = self.server.tools["workspace_write_file"]("src/example.txt", "hello")
        self.assertEqual(result["status"], "WRITTEN")
        self.assertEqual(self.server.tools["workspace_read_file"]("src/example.txt")["content"], "hello")

    def test_reject_path_traversal(self):
        with self.assertRaises(ValueError):
            self.server.tools["workspace_read_file"]("../outside.txt")

    def test_protected_files_cannot_be_written(self):
        with self.assertRaises(PermissionError):
            self.server.tools["workspace_write_file"]("AGENTS.md", "changed")
        with self.assertRaises(PermissionError):
            self.server.tools["workspace_write_file"]("Intelligent System/README.md", "changed")

    def test_command_execution_disabled_by_default(self):
        with patch.dict("os.environ", {"INTELLIGENT_SYSTEM_EXECUTION_ENABLED": "false"}):
            with self.assertRaises(PermissionError):
                self.server.tools["run_project_command"]("python", ["--version"])

    def test_non_allowlisted_command_rejected(self):
        with patch.dict("os.environ", {"INTELLIGENT_SYSTEM_EXECUTION_ENABLED": "true"}):
            with self.assertRaises(PermissionError):
                self.server.tools["run_project_command"]("powershell", ["-Command", "whoami"])


if __name__ == "__main__":
    unittest.main()
