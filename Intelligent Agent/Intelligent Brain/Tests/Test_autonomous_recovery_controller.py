"""Tests for Brain-owned autonomous recovery lifecycle."""
from __future__ import annotations
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Runtime"))
from AutonomousRecoveryController import AutonomousRecoveryController


class AutonomousRecoveryControllerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.controller = AutonomousRecoveryController(Path(self.temp.name) / "state.json", max_attempts=3)
        self.case_id = self.controller.start_case("MCP session evidence missing")["case"]["case_id"]

    def tearDown(self):
        self.temp.cleanup()

    def record(self, action, details, status="PASS", strategy="strategy-1"):
        return self.controller.record_result(self.case_id, action, strategy, status,
                                             "verified execution evidence", details)

    def test_recovery_lifecycle_reaches_complete_only_after_all_gates(self):
        steps = [
            ("DIAGNOSE_ROOT_CAUSE", {"root_cause": "client tool exposure missing", "owner": "Intelligent Brain", "diagnostic_evidence": "session tool inventory"}),
            ("PLAN_REPAIR", {"repair_plan": "reload client after config repair", "affected_paths": ["user MCP config"], "rollback_ref": "checkpoint-1"}),
            ("EXECUTE_REPAIR", {"execution_evidence": "client reload output", "rollback_ref": "checkpoint-1"}),
            ("RUN_FOCUSED_AND_REGRESSION_TESTS", {"focused_tests": "PASS", "regression_tests": "PASS"}),
            ("RUN_INDEPENDENT_QA", {"qa_automation": "PASS", "qa_testing": "PASS"}),
            ("BRAIN_FINAL_AUDIT", {"audit_evidence": "fresh audit", "all_gates_passed": True}),
        ]
        for action, details in steps:
            directive = self.controller.next_action(self.case_id)
            self.assertEqual(directive["operation"], action)
            result = self.record(action, details)
        self.assertEqual(result["phase"], "COMPLETE")

    def test_failure_returns_to_diagnosis_and_rejects_same_strategy(self):
        first = self.record("DIAGNOSE_ROOT_CAUSE", {}, status="FAIL", strategy="same")
        self.assertEqual(first["phase"], "DETECTED")
        repeat = self.record("DIAGNOSE_ROOT_CAUSE", {}, status="FAIL", strategy="same")
        self.assertEqual(repeat["status"], "STRATEGY_CHANGE_REQUIRED")
        changed = self.record("DIAGNOSE_ROOT_CAUSE", {"root_cause": "new cause", "owner": "Intelligent Brain", "diagnostic_evidence": "new logs"}, strategy="different")
        self.assertEqual(changed["phase"], "DIAGNOSED")

    def test_missing_executor_preserves_case_for_resume(self):
        result = self.controller.next_action(self.case_id, available_executor=False)
        self.assertEqual(result["state"], "WAITING_FOR_EXECUTOR_CAPABILITY")
        self.assertTrue(result["resume_same_case"])

    def test_blocked_without_hard_blocker_is_retried_not_terminal(self):
        result = self.record("DIAGNOSE_ROOT_CAUSE", {}, status="BLOCKED", strategy="blocked")
        self.assertEqual(result["phase"], "DETECTED")

    def test_only_structured_proven_hard_blocker_can_stop(self):
        result = self.record("DIAGNOSE_ROOT_CAUSE", {}, status="BLOCKED", strategy="blocked",
                             )
        self.assertEqual(result["phase"], "DETECTED")
        # The hard-blocker state is intentionally based on explicit structured evidence.
        hard = self.controller.record_result(self.case_id, "DIAGNOSE_ROOT_CAUSE", "new-strategy",
             "BLOCKED", "OS client restart unavailable",
             {"hard_blocker": True, "blocker_type": "HOST_CAPABILITY", "reason": "No host restart capability"})
        self.assertEqual(hard["phase"], "HARD_BLOCKED")


if __name__ == "__main__":
    unittest.main()
