"""Tests for dependency scheduling, retries and evidence-gated runtime completion."""
import sys
import tempfile
import unittest
from pathlib import Path

CORE_ROOT = Path(__file__).resolve().parents[1] / "Core"
GOVERNANCE_ROOT = Path(__file__).resolve().parents[1] / "Governance"
for root in (CORE_ROOT, GOVERNANCE_ROOT):
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
import intelligent_system as core
import agent_runtime
import governance


class AgentRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        core.DATA_DIR = Path(self.temp.name)
        core.TASKS_DIR = core.DATA_DIR / "tasks"
        agent_runtime.DATA_DIR = Path(self.temp.name)
        agent_runtime.RUNS_DIR = agent_runtime.DATA_DIR / "runs"

    def tearDown(self):
        self.temp.cleanup()

    def _task(self):
        task = core.create_task("Website", "Build a responsive website", ["Pages render", "Tests pass"])
        plan = {"roles": [
            {"role_id": "frontend", "title": "Frontend Engineer", "rationale": "Website UI",
             "responsibilities": ["Build responsive pages"], "depends_on": []}],
            "execution_order": ["frontend"], "lead_role": "frontend",
            "qa_roles": [{"owner": "QA Automation Engineer", "purpose": "Run tests"}]}
        core.submit_specialist_plan(task["task_id"], plan)
        return task

    def test_runtime_schedules_dependencies_in_order(self):
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent", ["mcp_tools", "terminal"])
        self.assertEqual(started["status"], "RUNNING")
        run_id = started["run"]["run_id"]
        self.assertEqual(started["next_action"]["action"]["action_id"], "project-inspection")
        self.assertEqual(agent_runtime.runtime_status(run_id)["execution_mode"], "HOST_AGENT_SEQUENTIAL")

    def test_failed_action_gets_bounded_retry_then_blocks(self):
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent")
        run_id = started["run"]["run_id"]
        action = started["next_action"]["action"]
        result = agent_runtime.report_action(run_id, action["action_id"], "FAIL", "Inspection command failed")
        self.assertEqual(result["action"]["status"], "RETRY_PENDING")
        retry = result["next"]["action"]
        self.assertEqual(retry["action_id"], action["action_id"])
        agent_runtime.report_action(run_id, retry["action_id"], "FAIL", "Still failing")
        retry2 = agent_runtime.next_action(run_id)["action"]
        agent_runtime.report_action(run_id, retry2["action_id"], "FAIL", "Third failure")
        self.assertEqual(agent_runtime.runtime_status(run_id)["state"], "BLOCKED")

    def test_not_verified_blocks_run(self):
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent")
        run_id = started["run"]["run_id"]
        action = started["next_action"]["action"]
        agent_runtime.report_action(run_id, action["action_id"], "NOT VERIFIED", "No terminal permission")
        self.assertEqual(agent_runtime.runtime_status(run_id)["state"], "BLOCKED")

    def test_finalization_requires_all_actions_and_task_evidence(self):
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent")
        run_id = started["run"]["run_id"]
        result = agent_runtime.finalize_run(run_id)
        self.assertEqual(result["status"], "NOT VERIFIED")


if __name__ == "__main__":
    unittest.main()
