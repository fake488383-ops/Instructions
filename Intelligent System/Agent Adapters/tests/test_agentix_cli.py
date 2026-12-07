import json
import sys
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

ADAPTERS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ADAPTERS_DIR))
sys.path.insert(0, str(ADAPTERS_DIR.parent / "MCP Server"))
import agentix_cli


class AgentixCLITests(unittest.TestCase):
    def test_status_command_emits_json(self):
        output = StringIO()
        with patch("sys.stdout", output):
            code = agentix_cli.main(["status"])
        self.assertEqual(code, 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result["expected_engineer_count"], 14)

    def test_plan_command_emits_structured_plan(self):
        output = StringIO()
        with patch("sys.stdout", output):
            code = agentix_cli.main(["plan", "--description", "Build API backend"])
        self.assertEqual(code, 0)
        result = json.loads(output.getvalue())
        self.assertIn("selected_engineers", result)


if __name__ == "__main__":
    unittest.main()
