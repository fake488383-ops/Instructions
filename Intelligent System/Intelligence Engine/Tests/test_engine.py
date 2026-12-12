import tempfile
import unittest
from pathlib import Path

from Core.engine import AutonomousIntelligentEngine
from Core.state import StateStore
from Coordination.coordinator import ENGINEER_ORDER, DOMAIN_ENGINEERS


class FakeAgent:
    def health(self):
        return {"healthy": True}

    def assess(self, name, task):
        return {"status": "RELEVANT" if name == "Backend Engineer" else "NO CHANGE REQUIRED"}

    def execute_domain(self, name, task):
        return {
            "status": "PASS",
            "self_test_status": "PASS",
            "self_test_evidence": "unit evidence",
            "evidence": "implementation evidence",
        }

    def qa_automation(self, task):
        return {"status": "PASS", "evidence": "automated test evidence"}

    def qa_testing(self, task):
        return {"status": "PASS", "evidence": "manual runtime evidence"}

    def recover(self, failure):
        return {"recovered": True}


class EngineTests(unittest.TestCase):
    def test_registry(self):
        self.assertEqual((len(ENGINEER_ORDER), len(DOMAIN_ENGINEERS)), (25, 23))
        self.assertEqual(
            ENGINEER_ORDER[-2:],
            ["QA Automation Engineer", "QA Testing Engineer"],
        )

    def test_complete_workflow(self):
        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(
                FakeAgent(), Path(directory) / "state.db"
            )
            task = engine.run_task("Test task")
            self.assertEqual(task["status"], "PASS")
            self.assertEqual(len(task["assessments"]), 25)
            self.assertIsNotNone(engine.get_task(task["task_id"]))

    def test_qa_evidence_gate(self):
        class Bad(FakeAgent):
            def qa_testing(self, task):
                return {"status": "PASS", "evidence": ""}

        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(
                Bad(), Path(directory) / "state.db"
            )
            self.assertEqual(engine.run_task("Test")["status"], "FAIL")

    def test_offline_blocks(self):
        class Offline(FakeAgent):
            def health(self):
                return {"healthy": False}

        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(
                Offline(), Path(directory) / "state.db"
            )
            with self.assertRaises(RuntimeError):
                engine.run_task("Test")

    def test_database_file_can_be_removed_after_use(self):
        with tempfile.TemporaryDirectory() as directory:
            database_path = Path(directory) / "state.db"
            store = StateStore(database_path)
            store.save(
                {
                    "task_id": "cleanup-check",
                    "updated_at": "2026-01-01T00:00:00+00:00",
                    "status": "PASS",
                }
            )
            self.assertEqual(store.get("cleanup-check")["status"], "PASS")
            database_path.unlink()
            self.assertFalse(database_path.exists())


if __name__ == "__main__":
    unittest.main()
