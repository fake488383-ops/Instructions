import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from Execution.recovery_executor import RecoveryExecutor


class FakeAdapter:
    def report_supported_agent_dispatch(self):
        return {"recovery_actions": ["refresh_session_status", "retrieve_session_output", "resume_existing_session"]}
    def retrieve_session_status(self, session_id):
        return {"state": "RUNNING"}
    def retrieve_session_output(self, session_id):
        return {"output": "recovered"}
    def resume_session(self, session_id, work_item):
        return {"accepted": True}


class RecoveryExecutorTests(unittest.TestCase):
    def setUp(self):
        self.config = {"recovery": {
            "enabled": True, "automatic_execution_enabled": True,
            "execute_allowlisted_actions": True,
            "auto_execute_only_safe_reversible_authorized_actions": True,
            "allowed_actions": ["refresh_session_status", "retrieve_session_output", "resume_existing_session"],
            "require_provider_capability_advertisement": True,
        }}
        self.session = {"runtime_session_id": "session-1"}
        self.temp = tempfile.TemporaryDirectory()
        self.run = {"recovery_attempts": []}
        self.strategy = {"action_id": "resume_existing_session",
                         "safe": True, "reversible": True, "authorized": True,
                         "runtime_session_id": "session-1"}

    def test_safe_allowlisted_resume_is_executed_and_verified(self):
        result = RecoveryExecutor(self.config, data_root=self.temp.name).execute(
            FakeAdapter(), self.strategy, self.session, self.run
        )
        self.assertEqual(result["status"], "VERIFIED")

    def test_action_outside_allowlist_is_blocked(self):
        strategy = dict(self.strategy, action_id="delete_project_files")
        result = RecoveryExecutor(self.config).execute(
            FakeAdapter(), strategy, self.session, self.run
        )
        self.assertEqual(result["status"], "BLOCKED")

    def test_missing_safety_metadata_is_not_auto_executed(self):
        strategy = dict(self.strategy, authorized=False)
        result = RecoveryExecutor(self.config).execute(
            FakeAdapter(), strategy, self.session, self.run
        )
        self.assertEqual(result["status"], "APPROVAL_REQUIRED")

    def test_failed_strategy_is_not_repeated(self):
        class FailedAdapter(FakeAdapter):
            def resume_session(self, session_id, work_item):
                return {"accepted": False}
        executor = RecoveryExecutor(self.config, data_root=self.temp.name)
        first = executor.execute(FailedAdapter(), self.strategy, self.session, self.run,
                                 task={"title": "task-a"})
        second = executor.execute(FakeAdapter(), self.strategy, self.session, self.run,
                                  task={"title": "task-a"})
        self.assertEqual(first["status"], "FAILED")
        self.assertEqual(second["status"], "SKIPPED_DUPLICATE")

    def tearDown(self):
        self.temp.cleanup()


if __name__ == "__main__":
    unittest.main()
