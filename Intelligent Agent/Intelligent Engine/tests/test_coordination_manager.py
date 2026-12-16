"""Tests for Engine-owned report gates, routing and task recovery decisions."""
import unittest

from coordination_manager import (
    build_next_action, classify_issue, evaluate_engineering_gate, evaluate_qa_gate,
    validate_engineer_report,
)


class CoordinationManagerTests(unittest.TestCase):
    def test_domain_engineer_report_requires_self_test_and_evidence(self):
        report = {"task_id": "t1", "engineer": "Backend Engineer", "status": "PASS",
                  "completed_work": "Fixed API", "evidence": ["api test output"],
                  "self_test": {"outcome": "PASS", "checks": ["pytest"], "evidence": ["exit 0"]}}
        self.assertEqual(validate_engineer_report(report, task_id="t1",
                         selected_engineers=["Backend Engineer"]), [])

    def test_unselected_engineer_cannot_report(self):
        report = {"task_id": "t1", "engineer": "Frontend Engineer", "status": "PASS",
                  "completed_work": "x", "evidence": ["x"],
                  "self_test": {"outcome": "PASS", "checks": ["x"], "evidence": ["x"]}}
        errors = validate_engineer_report(report, task_id="t1",
                    selected_engineers=["Backend Engineer"])
        self.assertTrue(errors)

    def test_engineering_gate_waits_for_every_selected_report(self):
        result = evaluate_engineering_gate({"task_id": "t1",
            "selected_engineers": ["Backend Engineer", "Frontend Engineer"],
            "engineer_reports": {"Backend Engineer": {"task_id": "t1", "engineer": "Backend Engineer",
                "status": "NO_CHANGE", "rationale": "No backend work required."}}})
        self.assertEqual(result["status"], "WAITING_FOR_ENGINEERS")
        self.assertEqual(result["missing_reports"], ["Frontend Engineer"])

    def test_host_problem_routes_to_connected_ai_agent(self):
        self.assertEqual(classify_issue(None)["owner"], "Connected AI Agent")
        self.assertEqual(classify_issue("Backend Engineer")["owner"], "Backend Engineer")

    def test_qa_failure_creates_engine_owned_repair_assignment(self):
        task = {"task_id": "t1", "selected_engineers": ["Backend Engineer"],
            "engineer_reports": {"Backend Engineer": {"task_id": "t1", "engineer": "Backend Engineer",
                "status": "NO_CHANGE", "rationale": "No backend work required."}},
            "qa": {"automation": {"status": "FAIL", "evidence": "test output",
                "findings": [{"responsible_engineer": "Backend Engineer",
                    "summary": "Fix API response", "evidence": "failing assertion"}]},
                "manual": {"status": "PASS", "evidence": "E2E passed"}}}
        decision = build_next_action(task)
        self.assertEqual(decision["status"], "REPAIR_REQUIRED")
        self.assertEqual(decision["repair_assignments"][0]["engineer"], "Backend Engineer")


    def test_qa_gate_rejects_pass_labels_without_execution_evidence(self):
        task = {"qa": {
            "automation": {"status": "PASS", "checks": ["pytest"], "evidence": "All tests passed."},
            "manual": {"status": "PASS", "checks": ["launch"], "evidence": "Application launched."},
        }}
        result = evaluate_qa_gate(task)
        self.assertEqual(result["status"], "REPAIR_REQUIRED")
        self.assertEqual(len(result["failures"]), 2)

    def test_qa_gate_requires_real_commands_and_application_interactions(self):
        import json
        task = {"qa": {
            "automation": {"status": "PASS", "checks": ["pytest"], "evidence": json.dumps({
                "commands": [{"command": "python -m pytest", "working_directory": "project",
                              "exit_code": 0, "passed": 12, "failed": 0}]
            })},
            "manual": {"status": "PASS", "checks": ["launch", "workflow"], "evidence": json.dumps({
                "launch": {"artifact_path": "build/App.exe", "attempted": True, "result": "PASS", "pid": 4321},
                "interactions": [{"action": "startup and primary workflow", "result": "PASS", "evidence": "Main window opened and primary workflow completed"}]
            })},
        }}
        result = evaluate_qa_gate(task)
        self.assertEqual(result["status"], "PASS")

if __name__ == "__main__":
    unittest.main()
