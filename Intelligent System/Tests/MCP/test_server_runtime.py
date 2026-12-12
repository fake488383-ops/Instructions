import unittest
import server

class MCPServerRuntimeTests(unittest.TestCase):
    def test_gateway_dispatch_activity_result_and_governance_flow(self):
        modules = server.intelligence_modules_status()
        self.assertEqual(modules["module_count"], 14)
        self.assertEqual(modules["status"], "MODULES_IMPORTED")

        packet = server.dispatch_task(
            task_description="Review architecture and validate task workflow",
            requested_engineers=["architecture"],
            required_evidence=["actual test output"]
        )
        task_id = packet["task_id"]
        recorded = server.record_agent_activity(task_id, "started", "Integration test host event")
        self.assertTrue(recorded["recorded"])
        activity = server.get_agent_activity(task_id)
        self.assertEqual(len(activity["events"]), 1)

        server.report_task_result(
            task_id=task_id,
            status="PASS",
            summary="In-process MCP gateway workflow test completed",
            evidence=["automated integration test result"]
        )
        review = server.governance_review_task(task_id, [{
            "check_id": "IS-INTEGRATION-1",
            "timestamp": "2026-12-09T00:00:00Z",
            "status": "PASS",
            "evidence": ["automated integration test result"]
        }])
        self.assertEqual(review["decision"], "COMPLIANT_FOR_REVIEW")

if __name__ == "__main__":
    unittest.main()
