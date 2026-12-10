import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from autonomous_intelligent_engine import analyze_and_plan


class UnifiedEngineTests(unittest.TestCase):
    def test_returns_autonomous_execution_plan_and_audit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.py").write_text("print('ok')\n", encoding="utf-8")
            result = analyze_and_plan(root, [])
            self.assertEqual(result["status"], "ANALYSIS_COMPLETE")
            self.assertTrue(result["autonomous_execution_required"])
            self.assertIn("audit", result)
            self.assertIn("impact", result)
            self.assertTrue(result["next_actions"])


if __name__ == "__main__":
    unittest.main()
