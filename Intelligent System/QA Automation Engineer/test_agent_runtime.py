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

    def test_actionable_failures_keep_repair_loop_active_until_pass(self):
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent")
        run_id = started["run"]["run_id"]
        action = started["next_action"]["action"]
        for attempt in range(5):
            result = agent_runtime.report_action(
                run_id, action["action_id"], "FAIL", f"Observed failure {attempt + 1}; repair attempted"
            )
            self.assertEqual(result["action"]["status"], "RETRY_PENDING")
            self.assertEqual(agent_runtime.runtime_status(run_id)["state"], "RUNNING")
            action = agent_runtime.next_action(run_id)["action"]
            self.assertEqual(action["action_id"], "project-inspection")
        self.assertEqual(len(action["attempt_history"]), 5)
        self.assertEqual([item["status"] for item in action["attempt_history"]], ["FAIL"] * 5)
        passed = agent_runtime.report_action(
            run_id, action["action_id"], "PASS", "Inspection now succeeds",
            ["fresh terminal output: project tree inspected"]
        )
        self.assertEqual(passed["action"]["status"], "COMPLETED")
        self.assertEqual(agent_runtime.runtime_status(run_id)["state"], "RUNNING")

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

    def test_repeated_failure_signature_requires_alternate_strategy(self):
        task = self._task()
        started = agent_runtime.start_run(task["task_id"], "test-agent")
        run_id = started["run"]["run_id"]
        action = started["next_action"]["action"]
        agent_runtime.report_action(run_id, action["action_id"], "FAIL",
                                    "Same compiler error", ["error C2039 at file.cpp:42"])
        action = agent_runtime.next_action(run_id)["action"]
        result = agent_runtime.report_action(run_id, action["action_id"], "FAIL",
                                             "Same compiler error", ["error C2039 at file.cpp:42"])
        self.assertTrue(result["action"]["no_progress_detected"])
        self.assertIn("materially different repair strategy", result["action"]["retry_guidance"])
        self.assertEqual(len(result["action"]["attempt_history"]), 2)
        self.assertEqual(result["status"], "RUNNING")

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


    def test_professional_workflow_has_baseline_review_regression_and_ui_qa(self):
        task = self._task()
        plan = __import__("orchestrator").build_execution_plan(core.get_task(task["task_id"]))
        ids = [item["action_id"] for item in plan["actions"]]
        expected = [
            "project-inspection", "pre_change-baseline", "impact-analysis",
            "implementation-plan", "specialist-frontend", "implementation-review",
            "build-and-run", "automated-qa", "regression-qa", "manual-qa",
            "acceptance-review", "governance-gate",
        ]
        self.assertEqual(ids, expected)
        self.assertTrue(plan["manual_qa_required"])
        by_id = {item["action_id"]: item for item in plan["actions"]}
        self.assertEqual(by_id["implementation-review"]["depends_on"], ["specialist-frontend"])
        self.assertEqual(by_id["regression-qa"]["depends_on"], ["automated-qa"])
        self.assertEqual(by_id["manual-qa"]["depends_on"], ["regression-qa"])

    def test_backend_only_task_does_not_force_manual_ui_qa(self):
        task = core.create_task("API validation", "Fix backend API response validation")
        plan = {"roles": [
            {"role_id": "backend", "title": "Backend Engineer", "rationale": "API behavior",
             "responsibilities": ["Fix API validation"], "depends_on": []}],
            "execution_order": ["backend"], "lead_role": "backend", "qa_roles": [
                {"owner": "QA Automation Engineer", "purpose": "Run API regression tests"}]}
        core.submit_specialist_plan(task["task_id"], plan)
        execution = __import__("orchestrator").build_execution_plan(core.get_task(task["task_id"]))
        ids = [item["action_id"] for item in execution["actions"]]
        self.assertFalse(execution["manual_qa_required"])
        self.assertNotIn("manual-qa", ids)
        self.assertIn("regression-qa", ids)


if __name__ == "__main__":
    unittest.main()
