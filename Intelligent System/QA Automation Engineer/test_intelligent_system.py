"""Unit tests for the framework coordination core; run with python -m unittest."""
import os
import tempfile
import unittest
from pathlib import Path

import intelligent_system as core


class IntelligentSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        core.DATA_DIR = Path(self.temp.name)
        core.TASKS_DIR = core.DATA_DIR / "tasks"

    def tearDown(self):
        self.temp.cleanup()

    def test_task_lifecycle_and_feedback(self):
        task = core.create_task("Voice button", "Add and verify a voice assistant button")
        self.assertEqual(task["state"], "PLANNED")
        failed = core.record_result(task["task_id"], "QA Engineer", "Microphone permission",
                                    "FAIL", "Permission prompt did not appear",
                                    expected="Prompt appears", actual="No prompt",
                                    evidence=["manual-note"])
        self.assertEqual(failed["status"], "FAIL")
        self.assertEqual(core.get_feedback(task["task_id"])[0]["to"], "AI Agent")
        passed = core.record_result(task["task_id"], "QA Engineer", "Microphone permission",
                                    "PASS", "Permission prompt appeared after fix")
        self.assertEqual(passed["status"], "PASS")
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"], "PASS",
                         "Latest passing retest resolves the active failure while preserving history")
        self.assertEqual(core.get_feedback(task["task_id"]), [])

    def test_unrun_checks_are_not_verified(self):
        task = core.create_task("Small change", "Update a label")
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"], "NOT VERIFIED")

    def test_invalid_status_rejected(self):
        task = core.create_task("Task", "Request")
        with self.assertRaises(ValueError):
            core.record_result(task["task_id"], "QA Engineer", "test", "MAYBE", "unknown")

    def test_health_reports_writable_store(self):
        self.assertEqual(core.health()["checks"]["task_store_writable"]["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
