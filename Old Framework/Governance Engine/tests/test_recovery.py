import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from Intelligence.recovery import FailureMemory, plan_recovery, task_fingerprint


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.memory = FailureMemory(Path(self.temp.name) / "failure-memory.jsonl")
        self.task = {"title": "Fix API timeout", "target": "gateway",
                     "acceptance_criteria": ["request succeeds"]}

    def tearDown(self):
        self.temp.cleanup()

    def test_fingerprint_is_stable(self):
        self.assertEqual(task_fingerprint(self.task), task_fingerprint(dict(self.task)))

    def test_failed_strategy_is_not_repeated(self):
        self.memory.record_failure(self.task, "retry_same", "Timed out", approach="Retry the same request")
        result = plan_recovery(self.task, [
            {"strategy_id": "retry_same", "approach": "Repeat identical request"},
            {"strategy_id": "reduce_payload", "approach": "Reduce payload and isolate timeout"}
        ], self.memory)
        self.assertEqual(result["status"], "READY_FOR_APPROVAL")
        self.assertEqual(result["next_strategy"]["strategy_id"], "reduce_payload")

    def test_same_approach_with_new_id_is_not_repeated(self):
        self.memory.record_failure(self.task, "attempt_a", "Timed out", approach="Retry same request")
        result = plan_recovery(self.task, [
            {"strategy_id": "attempt_b", "approach": "  retry   same request "},
            {"strategy_id": "alternative", "approach": "Split request and inspect gateway latency"}
        ], self.memory)
        self.assertEqual(result["next_strategy"]["strategy_id"], "alternative")

    def test_recovery_is_bounded(self):
        for sid in ("one", "two", "three"):
            self.memory.record_failure(self.task, sid, "Failed")
        result = plan_recovery(self.task, [
            {"strategy_id": "four", "approach": "New approach"}
        ], self.memory, max_attempts=3)
        self.assertEqual(result["status"], "ESCALATE")
        self.assertIsNone(result["next_strategy"])

    def test_only_explicitly_safe_reversible_authorized_strategy_is_auto_eligible(self):
        safe = plan_recovery(self.task, [{
            "strategy_id": "safe_retry",
            "approach": "Use a bounded read-only diagnostic",
            "safe": True,
            "reversible": True,
            "authorized": True,
        }], self.memory)
        self.assertEqual(safe["status"], "READY_FOR_AUTONOMOUS_EXECUTION")
        self.assertFalse(safe["approval_required"])

        unknown = plan_recovery(self.task, [{
            "strategy_id": "unknown_safety",
            "approach": "Change runtime configuration",
        }], self.memory)
        self.assertEqual(unknown["status"], "READY_FOR_APPROVAL")
        self.assertTrue(unknown["approval_required"])

    def test_external_blocker_stops_recovery(self):
        result = plan_recovery(self.task, [
            {"strategy_id": "one", "approach": "Try again"}
        ], self.memory, blocker="quota")
        self.assertEqual(result["status"], "BLOCKED")

    def test_secret_like_values_are_redacted(self):
        item = self.memory.record_failure(self.task, "strategy", "API_KEY=abc123 password:topsecret")
        self.assertNotIn("abc123", item["reason"])
        self.assertNotIn("topsecret", item["reason"])
        self.assertIn("[REDACTED]", item["reason"])

    def test_recurring_failure_categories_are_surfaced(self):
        self.memory.record_failure(self.task, "first", "Connection failed",
                                   error_category="network")
        self.memory.record_failure(self.task, "second", "Connection failed again",
                                   error_category="network")
        result = plan_recovery(self.task, [
            {"strategy_id": "third", "approach": "Use a different transport"}
        ], self.memory)
        self.assertEqual(result["recurring_failure_patterns"],
                         [{"category": "network", "occurrences": 2}])

    def test_corrupt_memory_line_is_ignored(self):
        self.memory.path.write_text("{bad json}\\n", encoding="utf-8")
        self.assertEqual(self.memory.records(), [])


if __name__ == "__main__":
    unittest.main()
