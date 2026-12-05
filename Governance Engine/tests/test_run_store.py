import sys
import tempfile
import unittest
from pathlib import Path

GOVERNANCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOVERNANCE_ROOT))
from Execution.run_store import RunStore


class RunStoreTests(unittest.TestCase):
    def test_run_checkpoint_round_trips_and_is_resumable(self):
        with tempfile.TemporaryDirectory() as temp:
            store = RunStore(temp)
            run = {
                "run_id": "run-123",
                "task_id": "task-1",
                "status": "NOT VERIFIED",
                "engineer_sessions": [{"runtime_session_id": "session-1"}],
            }
            store.save(run)
            self.assertEqual(store.load("run-123"), run)
            self.assertEqual(store.list_incomplete()[0]["run_id"], "run-123")

    def test_terminal_run_is_not_listed_as_incomplete(self):
        with tempfile.TemporaryDirectory() as temp:
            store = RunStore(temp)
            store.save({"run_id": "run-done", "status": "PASS"})
            self.assertEqual(store.list_incomplete(), [])

    def test_invalid_run_id_cannot_escape_checkpoint_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            store = RunStore(temp)
            with self.assertRaises(ValueError):
                store.load("../outside")


if __name__ == "__main__":
    unittest.main()
