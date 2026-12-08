"""Regression tests for crash-safe framework state persistence."""
import json
import tempfile
import unittest
from pathlib import Path

CORE_ROOT = Path(__file__).resolve().parents[1] / "Core"
import sys
if str(CORE_ROOT) not in sys.path:
    sys.path.insert(0, str(CORE_ROOT))

from storage_safety import atomic_write_json, file_lock


class StorageSafetyTests(unittest.TestCase):
    def test_atomic_json_write_replaces_existing_state(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "state.json"
            atomic_write_json(target, {"version": 1, "items": ["old"]})
            atomic_write_json(target, {"version": 2, "items": ["new"]})
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")),
                             {"version": 2, "items": ["new"]})
            self.assertEqual(list(Path(folder).glob("*.tmp")), [])

    def test_lock_releases_after_context_exit(self):
        with tempfile.TemporaryDirectory() as folder:
            lock = Path(folder) / "state.lock"
            with file_lock(lock):
                self.assertTrue(lock.exists())
                atomic_write_json(Path(folder) / "state.json", {"locked": True})
            with file_lock(lock):
                self.assertEqual(json.loads((Path(folder) / "state.json").read_text(encoding="utf-8")),
                                 {"locked": True})


if __name__ == "__main__":
    unittest.main()
