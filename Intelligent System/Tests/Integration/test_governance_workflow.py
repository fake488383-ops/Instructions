import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def load(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

supervision = load("test_supervision", "Governance Engine/supervision.py")
compliance = load("test_compliance", "Governance Engine/compliance_checker.py")
health = load("test_health_monitor", "Governance Engine/health_monitor.py")

class GovernanceWorkflowTests(unittest.TestCase):
    def test_pass_without_evidence_is_rejected_for_followup(self):
        task = {"task_id":"T1", "status":"PASS", "reports":[{"status":"PASS", "summary":"done", "evidence":[]}]}
        self.assertEqual(supervision.review_task(task)["decision"], "FOLLOW_UP_REQUIRED")
        self.assertEqual(compliance.review_compliance(task)["status"], "REVIEW_REQUIRED")
    def test_host_event_summary_is_explicit(self):
        result = health.summarize_events([{"event_type":"started"}])
        self.assertEqual(result["status"], "OBSERVATIONS_RECEIVED")
        self.assertFalse(result["continuous_background_monitoring"])

if __name__ == "__main__":
    unittest.main()
