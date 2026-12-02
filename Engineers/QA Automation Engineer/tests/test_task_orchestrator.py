import sys
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
sys.path.insert(0, str(HERE.parents[2]))
import unittest
from task_orchestrator import build_task_plan, discover_engineers

class TaskOrchestratorTests(unittest.TestCase):
    def test_discovers_35_charters(self):
        engineers = discover_engineers()
        self.assertEqual(len(engineers), 35)
        self.assertTrue(all(Path(item["charter"]).is_file() for item in engineers))

    def test_plan_has_five_phases_and_qa(self):
        plan = build_task_plan("Fix frontend CSS layout and test responsive behavior")
        self.assertEqual(len(plan["workflow"]), 5)
        self.assertIn("Frontend Engineer", plan["selected_engineers"])
        self.assertIn("QA Testing Engineer", plan["selected_engineers"])
        self.assertTrue(plan["safety"]["plan_only"])

    def test_empty_task_is_rejected(self):
        with self.assertRaises(ValueError):
            build_task_plan("  ")

if __name__ == "__main__":
    unittest.main()
