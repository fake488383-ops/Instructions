"""Integration tests for all 25 Engineer adapters."""
import unittest
from .team_runner import ENGINEER_ORDER, run_all_assessments

class TeamRunnerTests(unittest.TestCase):
    def test_all_25_assessments_are_returned_in_fixed_order(self):
        result=run_all_assessments("Review the complete application architecture and test plan")
        self.assertEqual(result["team_size"],25)
        self.assertEqual(result["completed_assessments"],25)
        self.assertEqual([item["engineer"] for item in result["results"]],ENGINEER_ORDER)
    def test_empty_task_is_rejected(self):
        with self.assertRaises(ValueError): run_all_assessments(" ")

if __name__=="__main__": unittest.main()
