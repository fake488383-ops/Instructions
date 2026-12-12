import unittest
from Core.agent_monitor import AgentEventMonitor
from Core.diagnostic_engine import classify_failure
from Core.self_healing_engine import propose_recovery
from Core.task_planner import build_plan
from Core.verification_engine import verify_check_records

class CoreWorkflowTests(unittest.TestCase):
    def test_plan_failure_recovery_and_evidence_flow(self):
        plan = build_plan([{"id":"inspect","dependencies":[]},{"id":"fix","dependencies":["inspect"]}])
        self.assertEqual(plan["status"], "PLAN_VALIDATED")
        diagnosis = classify_failure("AssertionError: test failed")
        recovery = propose_recovery(diagnosis)
        self.assertEqual(recovery["status"], "RECOVERY_PLAN_PROPOSED")
        monitor = AgentEventMonitor()
        monitor.record("T1", "fix_requested", "Owning Engineer assigned")
        self.assertEqual(len(monitor.list_for_task("T1")["events"]), 1)
        checked = verify_check_records([{"check_id":"C1","timestamp":"2026-12-09T00:00:00Z","status":"PASS","evidence":["test.log"]}])
        self.assertEqual(checked["status"], "RECORDS_VALID")

if __name__ == "__main__":
    unittest.main()
