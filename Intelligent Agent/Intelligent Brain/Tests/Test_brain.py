import unittest
from Brain import BrainAdapters, IntelligentBrain, DOMAIN_ENGINEERS, QA_ENGINEERS, ALL_ENGINEERS

class BrainTests(unittest.TestCase):
    def setUp(self):
        self.calls = {"activated": [], "assessed": [], "executed": [], "qa": [], "audited": []}
        def activate(role, task):
            self.calls["activated"].append(role)
            return {"status": "PASS", "activation_id": role}
        def assess(role, task, activation):
            self.calls["assessed"].append(role)
            if role in QA_ENGINEERS:
                return {"applicability": "NOT_APPLICABLE"}
            return {"applicability": "APPLICABLE" if role == "Backend Engineer" else "NOT_APPLICABLE"}
        def execute(role, task, assessment):
            self.calls["executed"].append(role)
            return {"status": "PASS", "evidence": ["self-test"]}
        def qa(role, task, reports):
            self.calls["qa"].append(role)
            return {"status": "PASS", "evidence": [role]}
        def audit(task, evidence):
            self.calls["audited"].append(True)
            return {"status": "PASS", "evidence": ["audit"]}
        self.brain = IntelligentBrain(BrainAdapters(activate, assess, execute, qa, audit))

    def test_all_25_activate_and_assess_before_work(self):
        result = self.brain.orchestrate_task("Implement backend API")
        self.assertEqual(len(self.calls["activated"]), 25)
        self.assertEqual(len(self.calls["assessed"]), 25)
        self.assertEqual(result["activated_engineers"], list(ALL_ENGINEERS))
        self.assertEqual(result["status"], "COMPLETED")

    def test_only_applicable_domain_engineer_implements(self):
        self.brain.orchestrate_task("Implement backend API")
        self.assertEqual(self.calls["executed"], ["Backend Engineer"])
        self.assertEqual(set(self.calls["qa"]), set(QA_ENGINEERS))

    def test_missing_adapters_are_rejected(self):
        with self.assertRaises(TypeError):
            IntelligentBrain(None)

    def test_empty_task_is_rejected(self):
        with self.assertRaises(ValueError):
            self.brain.orchestrate_task(" ")

    def test_team_size_is_exactly_25(self):
        self.assertEqual(len(ALL_ENGINEERS), 25)
        self.assertEqual(len(DOMAIN_ENGINEERS), 23)
        self.assertEqual(len(QA_ENGINEERS), 2)

if __name__ == "__main__":
    unittest.main()
