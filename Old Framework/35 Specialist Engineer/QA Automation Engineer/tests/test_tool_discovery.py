import sys,unittest
from pathlib import Path
from unittest.mock import patch
ENGINEERS_ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ENGINEERS_ROOT))
from tool_discovery import discover_tools

class ToolDiscoveryTests(unittest.TestCase):
    def test_unique_tool_inventory_respects_default_150_limit(self):
        result = discover_tools([
            "AI ML Engineer", "Backend Engineer", "Frontend Engineer",
            "QA Automation Engineer", "QA Testing Engineer",
        ], max_tools=2)
        self.assertEqual(result["tool_inventory"]["maximum_inspection_limit"], 2)
        self.assertEqual(result["tool_inventory"]["inspected_tools"], 2)
        self.assertEqual(result["tool_inventory"]["status"], "LIMIT_EXCEEDED")
        self.assertIn("standing approval", result["tool_inventory"]["next_action"])
        self.assertIn("dependency, active-workflow and ownership checks", result["tool_inventory"]["next_action"])
        self.assertFalse(result["safety"]["uninstalls_tools"])
        self.assertFalse(result["safety"]["tool_cleanup_requires_explicit_user_approval"])
        self.assertTrue(result["safety"]["standing_task_scope_approval_applies"])

    def test_limit_cannot_be_raised_above_150(self):
        with self.assertRaises(ValueError):
            discover_tools(["QA Automation Engineer"], max_tools=151)

    def test_availability_check_does_not_execute(self):
        with patch("tool_discovery.shutil.which",side_effect=lambda name:"/usr/bin/pytest" if name=="pytest" else None):
            result=discover_tools(["QA Automation Engineer"])
        tools={item["executable"]:item["available"] for item in result["engineers"][0]["tools"]}
        self.assertTrue(tools["pytest"])
        self.assertFalse(result["safety"]["executes_commands"])

if __name__=="__main__":
    unittest.main()
