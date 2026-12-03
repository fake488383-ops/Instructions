import sys,unittest
from pathlib import Path
from unittest.mock import patch
ENGINEERS_ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ENGINEERS_ROOT))
from tool_discovery import discover_tools

class ToolDiscoveryTests(unittest.TestCase):
    def test_availability_check_does_not_execute(self):
        with patch("tool_discovery.shutil.which",side_effect=lambda name:"/usr/bin/pytest" if name=="pytest" else None):
            result=discover_tools(["QA Automation Engineer"])
        tools={item["executable"]:item["available"] for item in result["engineers"][0]["tools"]}
        self.assertTrue(tools["pytest"])
        self.assertFalse(result["safety"]["executes_commands"])

if __name__=="__main__":
    unittest.main()
