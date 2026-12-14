import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[2] / "Tool Manager" / "tool_manager.py"
SPEC = importlib.util.spec_from_file_location("central_tool_manager_test", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
ToolManager = MODULE.ToolManager


class Adapter:
    def __init__(self):
        self.installs = []
    def discover_tools(self, request):
        return [
            {"name": "Playwright", "version": "1.2"},
            {"name": "Playwright", "version": "1.2"},
            {"name": "pytest", "version": "8"},
        ]
    def install_tool(self, request):
        self.installs.append(request)
        return {"status": "installed"}


class CentralToolManagerTests(unittest.TestCase):
    def test_deduplicates_discovery_and_tracks_engineer_access(self):
        with tempfile.TemporaryDirectory() as temp:
            adapter = Adapter()
            manager = ToolManager(adapter, Path(temp) / "registry.json")
            tools = manager.discover_tools({"task_id": "t1"}, "Frontend Engineer", "frontend")
            self.assertEqual(len(tools), 2)
            registry = json.loads((Path(temp) / "registry.json").read_text())
            self.assertEqual(registry["tools"]["playwright@1.2"]["requested_by"], ["Frontend Engineer"])

    def test_installation_routes_through_shared_adapter(self):
        with tempfile.TemporaryDirectory() as temp:
            adapter = Adapter()
            manager = ToolManager(adapter, Path(temp) / "registry.json")
            result = manager.install_tool(
                {"name": "ruff", "version": "0.9"}, "project",
                {"allow": ["*"], "approval_required": [], "deny": []},
                task={"engineer": "Backend Engineer"},
            )
            self.assertEqual(result["status"], "installed")
            self.assertEqual(len(adapter.installs), 1)
            self.assertTrue(adapter.installs[0]["deduplicate"])

    def test_global_install_requires_approval(self):
        with tempfile.TemporaryDirectory() as temp:
            manager = ToolManager(Adapter(), Path(temp) / "registry.json")
            with self.assertRaises(PermissionError):
                manager.install_tool(
                    "ruff", "global",
                    {"allow": ["*"], "approval_required": ["system_wide_or_global_tool_installation"], "deny": []},
                )


if __name__ == "__main__":
    unittest.main()
