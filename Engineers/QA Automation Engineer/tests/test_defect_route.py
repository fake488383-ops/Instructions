import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import unittest
from defect_route import classify, route_defect

class DefectRouteTests(unittest.TestCase):
    def test_frontend_issue_routes_to_frontend_and_qa(self):
        result = classify("CSS layout broken in frontend responsive UI")
        self.assertIn("Frontend Engineer", result["selected_engineers"])
        self.assertIn("QA Testing Engineer", result["selected_engineers"])

    def test_database_issue_routes_to_database(self):
        result = classify("SQL query index migration is slow")
        self.assertIn("Database Engineer", result["selected_engineers"])

    def test_defect_requires_review_and_retest(self):
        result = route_defect({"id": "D-1", "title": "UI button bug", "description": "button click fails"})
        self.assertTrue(result["requires_human_or_orchestrator_review"])
        self.assertEqual(result["qa_retest_owner"], "QA Testing Engineer")
        self.assertEqual(result["status"], "TRIAGED_PENDING_OWNER_ACCEPTANCE")

    def test_unknown_task_does_not_invent_primary_owner(self):
        result = classify("a completely unrelated xyz phrase")
        self.assertTrue(result["requires_orchestrator_review"])
        self.assertIn("QA Testing Engineer", result["selected_engineers"])

if __name__ == "__main__":
    unittest.main()
