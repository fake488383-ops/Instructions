import sys
import tempfile
import unittest
from pathlib import Path

FRAMEWORK_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(FRAMEWORK_DIR))

from development.development_engine import DevelopmentEngine


class DevelopmentEngineTests(unittest.TestCase):
    def test_task_lifecycle_requires_pass_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            engine = DevelopmentEngine(Path(temp))
            task = engine.start_task("test task")
            with self.assertRaises(RuntimeError):
                engine.finish_task(task["id"])
            engine.record_verification(task["id"], {"status": "NOT CONFIGURED"})
            with self.assertRaises(RuntimeError):
                engine.finish_task(task["id"])
            engine.record_verification(task["id"], {"status": "PASS"})
            finished = engine.finish_task(task["id"])
            self.assertEqual(finished["status"], "COMPLETED")

    def test_task_notes_are_persisted(self):
        with tempfile.TemporaryDirectory() as temp:
            engine = DevelopmentEngine(Path(temp))
            task = engine.start_task("notes")
            engine.add_note(task["id"], "implemented")
            self.assertEqual(engine.get_task(task["id"])["notes"][0]["text"], "implemented")


if __name__ == "__main__":
    unittest.main()
