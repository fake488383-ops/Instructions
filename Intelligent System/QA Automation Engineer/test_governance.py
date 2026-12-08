import unittest
import governance

class GovernanceTests(unittest.TestCase):
    def test_startup_blocks_without_live_agent_profile(self):
        self.assertEqual(governance.evaluate_startup({"status":"PASS"})["status"], "BLOCKED")
    def test_startup_passes_only_with_audit_and_connection(self):
        profile={"mcp_connected":True}
        self.assertEqual(governance.evaluate_startup({"status":"PASS"}, profile)["status"], "READY")
    def test_task_requires_all_acceptance_criteria(self):
        result=governance.evaluate_task_evidence({"acceptance_criteria":[{"status":"PASS"}],"results":[]})
        self.assertEqual(result["status"], "PASS")

if __name__ == "__main__": unittest.main()
