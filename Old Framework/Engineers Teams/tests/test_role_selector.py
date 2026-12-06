import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from role_selector import rank_engineers


class RoleSelectorTests(unittest.TestCase):
    def test_matching_role_is_ranked_first(self):
        profiles = [
            {"name": "Backend Engineer", "task_keywords": ["API", "backend"],
             "capabilities": ["REST API"], "domain_summary": "server services"},
            {"name": "UI UX Engineer", "task_keywords": ["design", "layout"],
             "capabilities": ["user interface"], "domain_summary": "visual design"}
        ]
        result = rank_engineers({"title": "Fix backend REST API"}, profiles)
        self.assertEqual(result["selected_engineers"][0]["name"], "Backend Engineer")

    def test_explicit_role_is_included(self):
        result = rank_engineers({"title": "Unclear", "required_engineer_roles": ["QA Testing Engineer"]},
                                [{"name": "QA Testing Engineer", "task_keywords": [],
                                  "capabilities": [], "domain_summary": ""}])
        self.assertEqual(result["selected_engineers"][0]["score"], 1.0)

    def test_no_match_is_not_fabricated(self):
        result = rank_engineers({"title": "Quantum banana"}, [
            {"name": "Data Platform Engineer", "task_keywords": ["SQL"], "capabilities": ["database"],
             "domain_summary": "data storage"}
        ])
        self.assertEqual(result["selection_status"], "NO_CONFIDENT_MATCH")


if __name__ == "__main__":
    unittest.main()
