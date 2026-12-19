"""Tests for persistent, evidence-backed Engineer experience retention."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "Runtime" / "Experience_Store.py"
SPEC = importlib.util.spec_from_file_location("intelligent_agent_experience_store", MODULE)
store = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(store)


class ExperienceStoreTests(unittest.TestCase):
    def test_store_retrieve_deduplicate_and_validate(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "lessons.json"
            first = store.record_lesson(
                task_id="task-1", engineer="Backend Engineer", domain="Backend",
                lesson="Reuse the existing API client.", evidence_ref="test-log:42",
                store_path=path,
            )
            duplicate = store.record_lesson(
                task_id="task-1", engineer="Backend Engineer", domain="Backend",
                lesson="Reuse the existing API client.", evidence_ref="test-log:42",
                store_path=path,
            )
            self.assertEqual(first["status"], "STORED")
            self.assertEqual(duplicate["status"], "DUPLICATE")
            self.assertEqual(len(store.retrieve_lessons("Backend Engineer", store_path=path)), 1)
            self.assertEqual(store.validate_store(path)["status"], "PASS")

    def test_proposals_are_not_returned_as_validated_lessons_by_default(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "lessons.json"
            store.record_lesson(
                task_id="task-2", engineer="Frontend Engineer", domain="Frontend",
                lesson="Potential UI improvement.", evidence_ref="design-note:1",
                validation_status="PROPOSAL", store_path=path,
            )
            self.assertEqual(store.retrieve_lessons("Frontend Engineer", store_path=path), [])
            self.assertEqual(len(store.retrieve_lessons(
                "Frontend Engineer", include_proposals=True, store_path=path
            )), 1)


if __name__ == "__main__":
    unittest.main()
