import tempfile
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from adaptive_learning_engine import record_experience_entry, search_experience_entries, validate_experience_entry

class AdaptiveLearningTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "history.jsonl"
    def tearDown(self):
        self.temp.cleanup()
    def record(self):
        return record_experience_entry(self.path, "Qt WebEngine launch", "runtime", "FAIL",
            "Check required Qt DLLs before launch.", "qa-evidence/launch.txt")["experience_id"]
    def test_new_lesson_is_not_trusted(self):
        self.record()
        self.assertEqual(search_experience_entries(self.path, "Qt DLL")["count"], 0)
    def test_pending_requires_opt_in(self):
        self.record()
        self.assertEqual(search_experience_entries(self.path, "Qt DLL", include_pending=True)["count"], 1)
    def test_pass_promotes_lesson(self):
        key = self.record()
        self.assertEqual(validate_experience_entry(self.path, key, "PASS", "Independent retest passed", "QA")["status"], "VERIFIED")
        self.assertEqual(search_experience_entries(self.path, "Qt DLL")["count"], 1)
    def test_failed_validation_rejects_lesson(self):
        key = self.record()
        validate_experience_entry(self.path, key, "FAIL", "Retest failed", "QA")
        self.assertEqual(search_experience_entries(self.path, "Qt DLL", include_pending=True)["count"], 0)
    def test_cannot_validate_twice(self):
        key = self.record()
        validate_experience_entry(self.path, key, "PASS", "Verified", "QA")
        with self.assertRaises(ValueError):
            validate_experience_entry(self.path, key, "PASS", "Again", "QA")

if __name__ == "__main__":
    unittest.main()
