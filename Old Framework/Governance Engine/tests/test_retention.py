import sys
import tempfile
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Logs"))
from retention import plan_cleanup, apply_cleanup


class RetentionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.now = datetime.now(timezone.utc)
        self.policy = {
            "enabled": True,
            "routine_logs_days": 30,
            "failure_logs_days": 90,
            "critical_governance_security_evidence_days": 180,
            "protect_active_runs": True,
            "protect_unresolved_incidents": True,
        }

    def tearDown(self):
        self.temp.cleanup()

    def _aged(self, name, days):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("log evidence", encoding="utf-8")
        stamp = (self.now - timedelta(days=days)).timestamp()
        import os
        os.utime(path, (stamp, stamp))
        return path

    def test_dry_run_does_not_delete_and_respects_retention_classes(self):
        routine = self._aged("routine.log", 31)
        failure = self._aged("error.log", 91)
        recent_security = self._aged("security.log", 100)
        active = self._aged("active-run.log", 400)
        incident = self._aged("unresolved-incident.log", 400)
        readme = self.root / "README.md"
        readme.write_text("keep", encoding="utf-8")

        plan = plan_cleanup(self.root, self.policy, self.now)
        paths = {Path(item["path"]).resolve() for item in plan["candidates"]}
        self.assertIn(routine.resolve(), paths)
        self.assertIn(failure.resolve(), paths)
        self.assertNotIn(recent_security.resolve(), paths)
        self.assertNotIn(active.resolve(), paths)
        self.assertNotIn(incident.resolve(), paths)
        self.assertNotIn(readme.resolve(), paths)
        self.assertTrue(routine.exists())
        self.assertFalse(plan["deletion_performed"])

    def test_changed_file_is_not_deleted_after_dry_run(self):
        target = self._aged("old.log", 40)
        plan = plan_cleanup(self.root, self.policy, self.now)
        target.write_text("newer content changed after scan", encoding="utf-8")
        result = apply_cleanup(plan, self.root)
        self.assertEqual(result["deleted_count"], 0)
        self.assertTrue(target.exists())
        self.assertTrue(result["errors"])

    def test_apply_deletes_only_planned_files_inside_log_root(self):
        expired = self._aged("old.log", 40)
        plan = plan_cleanup(self.root, self.policy, self.now)
        result = apply_cleanup(plan, self.root)
        self.assertEqual(result["deleted_count"], 1)
        self.assertFalse(expired.exists())


if __name__ == "__main__":
    unittest.main()
