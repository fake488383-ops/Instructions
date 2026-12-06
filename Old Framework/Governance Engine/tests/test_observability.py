import json
import sys
import tempfile
import unittest
from pathlib import Path

GOVERNANCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOVERNANCE_ROOT / "Logs"))
sys.path.insert(0, str(GOVERNANCE_ROOT / "Monitoring"))
from event_log import append_event
from health import assess_sessions


class ObservabilityTests(unittest.TestCase):
    def test_event_log_recursively_redacts_secret_fields_and_inline_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            append_event("audit.jsonl", {
                "timestamp": "forged",
                "api_token": "top-secret",
                "details": "Authorization: Bearer abc.def.ghi password=hunter2",
                "nested": [{"client_secret": "hidden"}],
            }, logs_root=root)
            record = json.loads((root / "audit.jsonl").read_text(encoding="utf-8"))
            rendered = json.dumps(record)
            self.assertNotIn("top-secret", rendered)
            self.assertNotIn("abc.def.ghi", rendered)
            self.assertNotIn("hunter2", rendered)
            self.assertNotIn("hidden", rendered)
            self.assertNotEqual(record["timestamp"], "forged")

    def test_event_log_rejects_non_log_file_extensions(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                append_event("README.md", {"event": "must not corrupt docs"}, logs_root=tmp)

    def test_event_log_rejects_paths_outside_logs_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Logs"
            root.mkdir()
            with self.assertRaises(PermissionError):
                append_event("../outside.jsonl", {"event": "blocked"}, logs_root=root)

    def test_health_check_handles_naive_and_invalid_timestamps(self):
        result = assess_sessions([
            {"runtime_session_id": "naive", "last_observed_at": "2026-12-04T07:00:00"},
            {"runtime_session_id": "invalid", "last_observed_at": "not-a-date"},
        ])
        self.assertEqual(len(result["observations"]), 2)
        self.assertIsInstance(result["observations"][0]["stale"], bool)
        self.assertTrue(result["observations"][1]["stale"])


if __name__ == "__main__":
    unittest.main()
