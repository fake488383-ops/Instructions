import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINEERS_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ENGINEERS_ROOT))
import tool_discovery
from tool_discovery import discover_tools


class ToolDiscoveryTests(unittest.TestCase):
    def _fixture_root(self, root: Path):
        for name, tools in {
            "Example Engineer": ["python", "pytest"],
            "QA Automation Engineer": ["pytest", "coverage"],
        }.items():
            folder = root / name
            folder.mkdir()
            (folder / "CAPABILITY_PROFILE.json").write_text(
                json.dumps({"recommended_tools": ["Use trusted tools"], "tool_executables": tools}),
                encoding="utf-8",
            )

    def test_unique_tool_inventory_respects_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture_root(root)
            with patch.object(tool_discovery, "ROOT", root):
                result = discover_tools(["Example Engineer", "QA Automation Engineer"], max_tools=2)
        self.assertEqual(result["tool_inventory"]["maximum_inspection_limit"], 2)
        self.assertEqual(result["tool_inventory"]["inspected_tools"], 2)
        self.assertEqual(result["tool_inventory"]["status"], "LIMIT_EXCEEDED")
        self.assertFalse(result["safety"]["uninstalls_tools"])

    def test_limit_cannot_be_raised_above_150(self):
        with self.assertRaises(ValueError):
            discover_tools(["QA Automation Engineer"], max_tools=151)

    def test_availability_check_does_not_execute(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture_root(root)
            with patch.object(tool_discovery, "ROOT", root), patch(
                "tool_discovery.shutil.which",
                side_effect=lambda name: "/usr/bin/pytest" if name == "pytest" else None,
            ):
                result = discover_tools(["QA Automation Engineer"])
        tools = {item["executable"]: item["available"] for item in result["engineers"][0]["tools"]}
        self.assertTrue(tools["pytest"])
        self.assertFalse(result["safety"]["executes_commands"])


if __name__ == "__main__":
    unittest.main()
