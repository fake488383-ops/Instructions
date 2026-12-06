import sys
import time
import unittest
from pathlib import Path
from datetime import datetime, timedelta, timezone

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from Monitoring.watchdog import ContinuousWatchdog


class FakeAdapter:
    def __init__(self, response):
        self.response = response
    def retrieve_session_status(self, session_id):
        return self.response


class WatchdogTests(unittest.TestCase):
    def test_detects_provider_reported_failure(self):
        run = {"run_id": "w1", "engineer_sessions": [
            {"role_id": "Backend Engineer", "runtime_session_id": "s1"}
        ]}
        watchdog = ContinuousWatchdog(run, FakeAdapter({"state": "FAILED"}),
                                      poll_interval_seconds=1)
        watchdog.start()
        time.sleep(0.05)
        self.assertTrue(watchdog.stop())
        self.assertEqual(run["watchdog_events"][0]["kind"], "SESSION_FAILURE")

    def test_stale_detection_requires_provider_timestamp(self):
        run = {"engineer_sessions": [{"runtime_session_id": "s1"}]}
        watchdog = ContinuousWatchdog(
            run, FakeAdapter({"state": "RUNNING"}),
            poll_interval_seconds=1, stale_after_seconds=30,
        )
        watchdog._poll_session(run["engineer_sessions"][0])
        self.assertEqual(run["engineer_sessions"][0]["watchdog_progress_signal"], "UNAVAILABLE")
        self.assertEqual(run.get("watchdog_events", []), [])

    def test_stale_detection_uses_real_provider_timestamp(self):
        old = (datetime.now(timezone.utc) - timedelta(minutes=5)).isoformat()
        run = {"engineer_sessions": [{"runtime_session_id": "s1"}]}
        watchdog = ContinuousWatchdog(
            run, FakeAdapter({"state": "RUNNING", "updated_at": old}),
            stale_after_seconds=30,
        )
        watchdog._poll_session(run["engineer_sessions"][0])
        self.assertEqual(run["watchdog_events"][0]["kind"], "STALE_SESSION")


if __name__ == "__main__":
    unittest.main()
