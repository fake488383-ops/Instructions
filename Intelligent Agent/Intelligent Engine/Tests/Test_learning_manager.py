from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sys
ENGINE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE_ROOT))

import learning_manager


class LearningManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        root = Path(self.temp.name)
        self.lessons = root / "verified_lessons.json"
        self.proposals = root / "improvement_proposals.json"
        self.patches = [
            patch.object(learning_manager, "LESSONS_PATH", self.lessons),
            patch.object(learning_manager, "PROPOSALS_PATH", self.proposals),
        ]
        for item in self.patches:
            item.start()

    def tearDown(self):
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def test_unverified_lesson_is_rejected(self):
        with self.assertRaises(ValueError):
            learning_manager.record_verified_lesson(
                "T-1", "signature", "lesson", ["log"], {"status": "FAIL", "checks": []}
            )

    def test_verified_lesson_is_persisted(self):
        result = learning_manager.record_verified_lesson(
            "T-2", "build-failure", "Pin the compatible compiler version",
            ["build log", "successful rebuild"],
            {"status": "PASS", "checks": [{"name": "rebuild", "result": "PASS", "evidence": "exit code 0"}]},
        )
        self.assertEqual(result["status"], "RECORDED")
        self.assertTrue(self.lessons.is_file())

    def test_proposal_needs_passing_regression_before_promotion(self):
        learning_manager.propose_improvement(
            "IMP-1", "workflow", "Improve recovery diagnosis", "Repeated root cause observed",
            ["three verified task outcomes"], ["run Engine unit tests"], "commit:abc123",
        )
        with self.assertRaises(ValueError):
            learning_manager.promote_improvement("IMP-1", {"status": "FAIL", "checks": []})
        result = learning_manager.promote_improvement("IMP-1", {
            "status": "PASS",
            "checks": [{"command": "python -m unittest", "working_directory": ".", "exit_code": 0,
                        "passed": 12, "failed": 0}],
        })
        self.assertEqual(result["status"], "PROMOTED")

    def test_protected_policy_cannot_be_self_modified(self):
        with self.assertRaises(PermissionError):
            learning_manager.propose_improvement(
                "IMP-2", "permissions", "Change permissions", "No", ["evidence"], ["test"], "rollback"
            )


if __name__ == "__main__":
    unittest.main()
