import unittest
import sys
from pathlib import Path
GOVERNANCE_ROOT = Path(__file__).resolve().parents[1] / "Governance"
if str(GOVERNANCE_ROOT) not in sys.path:
    sys.path.insert(0, str(GOVERNANCE_ROOT))
import governance

class GovernanceTests(unittest.TestCase):
    def test_startup_blocks_without_live_agent_profile(self):
        self.assertEqual(governance.evaluate_startup({"status":"PASS"})["status"], "BLOCKED")
    def test_startup_passes_only_with_audit_and_connection(self):
        profile={"agent_id":"test-agent","mcp_connected":True,"evidence":["MCP handshake succeeded"]}
        self.assertEqual(governance.evaluate_startup({"status":"PASS"}, profile)["status"], "READY")
    def test_task_requires_all_acceptance_criteria_and_qa(self):
        task={"acceptance_criteria":["feature works"],"acceptance_results":{"feature works":{"status":"PASS","evidence":["acceptance-log"]}},
              "checks":[{"test_name":"unit","status":"PASS","evidence":["unit-test-log"]}]}
        self.assertEqual(governance.evaluate_task_evidence(task)["status"], "PASS")
    def test_pass_without_evidence_is_not_verified(self):
        task={"acceptance_criteria":["feature works"],"acceptance_results":{"feature works":{"status":"PASS"}},
              "checks":[{"test_name":"unit","status":"PASS","evidence":["unit-test-log"]}]}
        self.assertEqual(governance.evaluate_task_evidence(task)["status"], "NOT VERIFIED")

    def test_open_feedback_blocks_task_pass(self):
        task={"acceptance_criteria":["feature works"],"acceptance_results":{"feature works":{"status":"PASS","evidence":["acceptance-log"]}},
              "checks":[{"test_name":"unit","status":"PASS","evidence":["unit-test-log"]}],
              "feedback":[{"resolved_at":None}]}
        self.assertEqual(governance.evaluate_task_evidence(task)["status"], "NOT VERIFIED")

    def test_task_without_qa_evidence_is_not_verified(self):
        task={"acceptance_criteria":["feature works"],"acceptance_results":{"feature works":{"status":"PASS"}},"checks":[]}
        self.assertEqual(governance.evaluate_task_evidence(task)["status"], "NOT VERIFIED")

if __name__ == "__main__": unittest.main()
