import importlib
import unittest

reporting = importlib.import_module(
    "Intelligent System.Intelligent Engine.Reporting.final_report"
)


class FinalReportTests(unittest.TestCase):
    def payload(self):
        return {
            "before_after": [{"before": "Old UI", "after": "Updated UI"}],
            "engineer_summary": [{"engineer": "Frontend Engineer", "contribution": "Updated UI."}],
            "testing_summary": [{"tool": "pytest", "type": "Unit", "feature": "UI state", "latency": "N/A", "count": 3, "status": "PASS"}],
            "execution_summary": [],
            "problem_solution": [{"problem": "Missing test", "solution": "Added test."}],
            "suggestions": [{"title": f"Suggestion {i}", "benefit": "Improves maintainability."} for i in range(1, 8)],
            "completion": {"status": "BLOCKED", "summary": "Some checks remain.", "stop_reason": "Host capability unavailable."},
        }

    def test_renders_all_required_sections_and_apply_all(self):
        report = reporting.render_task_final_report("IS-TEST01", self.payload())
        for section in ("BEFORE / AFTER", "ENGINEER SUMMARY", "TESTING SUMMARY",
                        "EXECUTION SUMMARY", "PROBLEM & SOLUTION",
                        "SUGGESTION SUMMARY", "COMPLETION", "Apply All", "BLOCKED"):
            self.assertIn(section, report)

    def test_requires_exactly_seven_suggestions(self):
        payload = self.payload()
        payload["suggestions"] = payload["suggestions"][:6]
        with self.assertRaises(ValueError):
            reporting.render_task_final_report("IS-TEST01", payload)

    def test_missing_execution_metrics_are_not_invented(self):
        report = reporting.render_task_final_report("IS-TEST01", self.payload())
        self.assertIn("N/A", report)


if __name__ == "__main__":
    unittest.main()
