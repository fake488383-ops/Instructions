"""Tests for quota-aware pending-work recovery; no host is contacted."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from runtime.pending_resume import pending_work, recovery_report, resume_allowed


def _write_quota(root: Path, retry_at: int, blocked: bool = True) -> None:
    runtime = root / ".runtime"
    runtime.mkdir(parents=True, exist_ok=True)
    (runtime / "quota_state.json").write_text(
        json.dumps({"blocked": blocked, "retry_at_epoch_ms": retry_at}), encoding="utf-8"
    )


def _write_ledger(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ledger = {
        "schema_version": 1,
        "tasks": {
            "task-open": {
                "status": "IN_PROGRESS",
                "title": "Open task",
                "selected_engineers": ["Backend Engineer", "QA Testing Engineer"],
                "engineer_handoffs": {"Backend Engineer": {"status": "PASS"}},
                "defects": [{"defect_id": "DEF-1", "status": "OPEN"}],
                "required_gates": {"tests": True, "manual_qa": True},
                "verifications": {"tests": {"status": "PASS"}},
            },
            "task-done": {"status": "COMPLETE", "selected_engineers": [], "defects": [], "required_gates": {}},
        },
    }
    path.write_text(json.dumps(ledger), encoding="utf-8")


class PendingResumeTests(unittest.TestCase):
    def test_quota_blocks_before_retry_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_quota(root, retry_at=10_000)
            result = resume_allowed(root, now_ms=5_000)
        self.assertFalse(result["allowed"])
        self.assertTrue(result["blocked"])
        self.assertEqual(result["remaining_seconds"], 5)

    def test_quota_allows_after_retry_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_quota(root, retry_at=10_000)
            result = resume_allowed(root, now_ms=10_001)
        self.assertTrue(result["allowed"])
        self.assertFalse(result["blocked"])

    def test_missing_quota_state_allows_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(resume_allowed(Path(tmp))["allowed"])

    def test_pending_work_lists_outstanding_items(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "ledger.json"
            _write_ledger(ledger)
            tasks = pending_work(ledger)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["task_id"], "task-open")
        self.assertEqual(tasks[0]["outstanding_handoffs"], ["QA Testing Engineer"])
        self.assertEqual(tasks[0]["open_defects"], ["DEF-1"])
        self.assertEqual(tasks[0]["missing_gates"], ["manual_qa"])

    def test_recovery_report_not_ready_while_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _write_quota(root, retry_at=10_000)
            ledger = Path(tmp) / "ledger.json"
            _write_ledger(ledger)
            report = recovery_report(root, ledger, now_ms=5_000)
        self.assertFalse(report["resume_ready"])
        self.assertIn("retry window", report["next_action"])

    def test_recovery_report_ready_when_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            _write_quota(root, retry_at=10_000)
            ledger = Path(tmp) / "ledger.json"
            _write_ledger(ledger)
            report = recovery_report(root, ledger, now_ms=20_000)
        self.assertTrue(report["resume_ready"])
        self.assertEqual(len(report["pending_tasks"]), 1)

    def test_invalid_quota_state_is_treated_as_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Engineers"
            runtime = root / ".runtime"
            runtime.mkdir(parents=True)
            (runtime / "quota_state.json").write_text("{not json", encoding="utf-8")
            self.assertTrue(resume_allowed(root)["allowed"])

    def test_missing_ledger_has_no_pending_tasks(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(pending_work(Path(tmp) / "absent.json"), [])

    def test_invalid_ledger_has_no_pending_tasks(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "ledger.json"
            ledger.write_text("[1, 2, 3]", encoding="utf-8")
            self.assertEqual(pending_work(ledger), [])

    def test_no_pending_work_reports_clear_next_action(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = recovery_report(Path(tmp) / "Engineers", Path(tmp) / "ledger.json")
        self.assertFalse(report["resume_ready"])
        self.assertEqual(report["next_action"], "No pending work.")


if __name__ == "__main__":
    unittest.main()
