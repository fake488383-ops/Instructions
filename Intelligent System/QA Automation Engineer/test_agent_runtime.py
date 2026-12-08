"""Tests for dependency scheduling, retries and evidence-gated runtime completion."""
import sys
import tempfile
import unittest
from pathlib import Path

CORE_ROOT = Path(__file__).resolve().parents[1] / "Core"
GOVERNANCE_ROOT = Path(__file__).resolve().parents[1] / "Governance"
ADAPTER_ROOT = Path(__file__).resolve().parents[1] / "Adapters"
for root in (CORE_ROOT, GOVERNANCE_ROOT, ADAPTER_ROOT):
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
import intelligent_system as core
import agent_runtime
import governance
import adapter_manager


class AgentRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        core.DATA_DIR = Path(self.temp.name)
        core.TASKS_DIR = core.DATA_DIR / "tasks"
        agent_runtime.DATA_DIR = Path(self.temp.name)
        agent_runtime.RUNS_DIR = agent_runtime.DATA_DIR / "runs"
        self.old_adapter_root = adapter_manager.ADAPTER_ROOT
        adapter_manager.ADAPTER_ROOT = Path(self.temp.name) / "Adapters"
        adapter_manager.register_agent("test-agent", "Test Agent",
            ["mcp_tools", "terminal"], True,
            ["MCP initialize and tools/list succeeded"],
            {"mcp_tools": "tools/list returned framework tools", "terminal": "harmless version command succeeded"})

    def tearDown(self):
        adapter_manager.ADAPTER_ROOT = self.old_adapter_root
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
        # A second poll cannot silently start another action while the first is leased.
        second = agent_runtime.next_action(run_id)
        self.assertEqual(second["status"], "ACTION_IN_PROGRESS")
        self.assertEqual(second["action"]["action_id"], "project-inspection")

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

    def test_runtime_requires_registered_connected_adapter(self):
        adapter_manager.ADAPTER_ROOT = Path(self.temp.name) / "empty-adapters"
        task = self._task()
        with self.assertRaises(PermissionError):
            agent_runtime.start_run(task["task_id"], "unknown-agent")

    def test_unverified_subagent_claim_is_not_used_for_dispatch(self):
        adapter_manager.register_agent("test-agent", "Test Agent", ["subagents"], True,
            ["MCP handshake succeeded"])
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent", ["subagents"])
        self.assertEqual(started["run"]["execution_mode"], "HOST_AGENT_SEQUENTIAL")

    def test_verified_subagent_capability_enables_host_handoff_mode(self):
        adapter_manager.register_agent("test-agent", "Test Agent", ["subagents"], True,
            ["MCP handshake succeeded"], {"subagents": "Host reported native subagent tool and a successful test dispatch"})
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent")
        self.assertEqual(started["run"]["execution_mode"], "HOST_SUBAGENT_HANDOFF")
        self.assertEqual(started["next_action"]["dispatch"]["mode"], "HOST_SUBAGENT_HANDOFF")

    def test_pass_action_requires_evidence(self):
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent")
        run_id = started["run"]["run_id"]
        action = started["next_action"]["action"]
        with self.assertRaises(ValueError):
            agent_runtime.report_action(run_id, action["action_id"], "PASS", "Done without evidence")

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
