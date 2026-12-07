import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from planner import build_development_plan


class DevelopmentPlannerTests(unittest.TestCase):
    def test_selects_profile_matching_engineer(self):
        roles = [{"name": "Backend Engineer", "profile": {
            "task_keywords": ["API", "database"], "capabilities": ["Python backend"]
        }}]
        plan = build_development_plan("Build API database service", roles, requires_build=True)
        self.assertEqual(plan["status"], "READY_FOR_AGENT_REVIEW")
        self.assertEqual(plan["selected_engineers"], ["Backend Engineer"])
        self.assertTrue(plan["required_gates"]["build"])

    def test_empty_task_fails(self):
        self.assertEqual(build_development_plan(" ", [])["status"], "FAIL")

    def test_no_match_requires_agent_review(self):
        plan = build_development_plan("Create a quantum garden", [])
        self.assertEqual(plan["status"], "NEEDS_AGENT_REVIEW")
        self.assertEqual(plan["selected_engineers"], [])


if __name__ == "__main__":
    unittest.main()
