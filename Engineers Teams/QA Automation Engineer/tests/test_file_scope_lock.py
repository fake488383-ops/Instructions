import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import unittest
from file_scope_lock import acquire, release

class FileScopeLockTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / ".git").mkdir()
        (self.root / "sample.txt").write_text("safe", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_lock_acquire_and_release(self):
        lock = acquire("sample.txt", "test-agent", ttl=60, repo=str(self.root))
        self.assertEqual(lock["owner"], "test-agent")
        self.assertTrue(release("sample.txt", lock["token"], repo=str(self.root)))

    def test_second_owner_cannot_acquire_active_lock(self):
        acquire("sample.txt", "first", ttl=60, repo=str(self.root))
        with self.assertRaises(RuntimeError):
            acquire("sample.txt", "second", ttl=60, repo=str(self.root))

    def test_wrong_token_cannot_release(self):
        acquire("sample.txt", "first", ttl=60, repo=str(self.root))
        with self.assertRaises(PermissionError):
            release("sample.txt", "wrong-token", repo=str(self.root))

    def test_path_traversal_is_rejected(self):
        with self.assertRaises(ValueError):
            acquire("../outside.txt", "agent", ttl=60, repo=str(self.root))

if __name__ == "__main__":
    unittest.main()
