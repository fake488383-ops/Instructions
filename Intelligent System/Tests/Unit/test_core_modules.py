import unittest
from Core import (
    agent_monitor, architecture_intelligence, autonomous_orchestrator,
    diagnostic_engine, memory_engine, performance_optimizer, project_analyzer,
    recovery_manager, safety_policy_engine, self_healing_engine,
    self_improvement_engine, task_planner, tool_manager, verification_engine,
)

class CoreModuleTests(unittest.TestCase):
    def test_task_plan_orders_dependencies(self):
        result = task_planner.build_plan([{"id":"b","dependencies":["a"]},{"id":"a","dependencies":[]}])
        self.assertEqual(result["execution_order"], ["a", "b"])
    def test_task_plan_rejects_cycle(self):
        with self.assertRaises(ValueError):
            task_planner.build_plan([{"id":"a","dependencies":["b"]},{"id":"b","dependencies":["a"]}])
    def test_event_monitor_requires_explicit_events(self):
        monitor = agent_monitor.AgentEventMonitor()
        monitor.record("T1", "started", "Agent began work")
        self.assertEqual(monitor.list_for_task("T1")["events"][0]["event_type"], "started")
    def test_diagnostic_classification_is_not_confirmed_root_cause(self):
        result = diagnostic_engine.classify_failure("ModuleNotFoundError: No module named x")
        self.assertEqual(result["category"], "DEPENDENCY")
        self.assertFalse(result["root_cause_confirmed"])
    def test_recovery_is_plan_only(self):
        result = self_healing_engine.propose_recovery({"category":"TEST_FAILURE"})
        self.assertFalse(result["automatic_execution"])
    def test_safety_requires_approval_for_destructive_action(self):
        self.assertFalse(safety_policy_engine.evaluate_action("delete production data")["allowed_to_proceed"])
    def test_benchmark_comparison(self):
        result = performance_optimizer.compare_benchmarks({"latency_ms":100},{"latency_ms":80})
        self.assertEqual(result["metrics"]["latency_ms"]["change_percent"], -20.0)
    def test_evidence_pass_requires_reference(self):
        result = verification_engine.verify_check_records([{"check_id":"C1","timestamp":"now","status":"PASS"}])
        self.assertEqual(result["status"], "RECORDS_INVALID")
    def test_improvement_requires_evidence(self):
        self.assertEqual(self_improvement_engine.propose_improvement("slow","","faster")["status"], "INSUFFICIENT_EVIDENCE")
    def test_rollback_requires_exact_approval(self):
        self.assertEqual(recovery_manager.validate_rollback_request("CP1","yes",False)["status"], "APPROVAL_REQUIRED")
    def test_tool_inventory_flags_duplicates(self):
        result = tool_manager.assess_inventory([{"name":"git"},{"name":"git"}])
        self.assertEqual(result["duplicate_names"], ["git"])
    def test_handoff_is_not_execution(self):
        result = autonomous_orchestrator.create_handoff("T1","a","b","review")
        self.assertEqual(result["status"], "HANDOFF_RECORDED_NOT_EXECUTED")
    def test_architecture_review(self):
        result = architecture_intelligence.assess_layout([{"path":"main.qml"}])
        self.assertEqual(result["status"], "REVIEW_REQUIRED")
    def test_memory_adapter_blocks_obvious_secret(self):
        with self.assertRaises(ValueError):
            memory_engine.save_non_secret(lambda **kwargs: kwargs, "project", "key", "api_key=secret")
    def test_project_analyzer_rejects_missing_path(self):
        with self.assertRaises(ValueError):
            project_analyzer.inspect_project("/path/that/does/not/exist")

if __name__ == "__main__":
    unittest.main()
