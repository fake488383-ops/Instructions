import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Runtime"))
import Brain

class IntelligentBrainTests(unittest.TestCase):
    def setUp(self):
        self.brain = Brain.IntelligentBrain()

    def test_fixed_team_has_exactly_25_roles(self):
        self.assertEqual(len(Brain.ENGINEER_NAMES), 25)
        self.assertEqual(len(Brain.DOMAIN_ENGINEERS), 23)
        self.assertEqual(len(Brain.QA_ROLES), 2)

    def test_brain_exposes_internal_readiness_evaluation(self):
        with patch.object(Brain, "evaluate_readiness_workflow", return_value={"status": "VERIFICATION_INCOMPLETE"}) as evaluate:
            self.assertEqual(self.brain.evaluate_readiness()["status"], "VERIFICATION_INCOMPLETE")
            evaluate.assert_called_once()

    def test_brain_exposes_autonomous_cognitive_architecture(self):
        result = self.brain.cognitive_status()
        self.assertEqual(result["architecture"], "Autonomous Cognitive Architecture")
        capability_ids = {item["id"] for item in result["core_capabilities"]}
        self.assertIn("self_repair", capability_ids)
        self.assertIn("self_evolution", capability_ids)
        self.assertIn("capability_development", capability_ids)

    def test_brain_prepares_development_task(self):
        with patch.object(Brain, "run_due_cleanup", return_value={"status": "SKIPPED"}), patch.object(Brain, "create_plan", return_value={"task_id": "T-1"}):
            result = self.brain.prepare_task("Implement a login API")
        self.assertEqual(result["component"], "Intelligent Brain")
        self.assertEqual(result["mode"], "DEVELOPMENT")

    def test_internal_audit_checks_all_workflow_gates(self):
        task = {"task_id": "T-1", "activated_engineers": [], "activities": [], "selected_engineers": [], "engineer_reports": {}, "qa": {"automation": None, "manual": None}}
        result = self.brain.audit_evidence(task)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("activation_gate", result)
        self.assertIn("engineering_gate", result)
        self.assertIn("qa_gate", result)

if __name__ == "__main__":
    unittest.main()
