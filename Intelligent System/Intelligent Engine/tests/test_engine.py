import importlib
import unittest

# The repository folder names contain spaces, so load the Engine package
# through importlib rather than importing its files as top-level modules.
engine_module = importlib.import_module("Intelligent System.Intelligent Engine.engine")
models_module = importlib.import_module("Intelligent System.Intelligent Engine.models")
coordination_module = importlib.import_module("Intelligent System.Intelligent Engine.coordination")
verification_module = importlib.import_module("Intelligent System.Intelligent Engine.verification")

IntelligentEngine = engine_module.IntelligentEngine
ENGINEER_ROLES = models_module.ENGINEER_ROLES
EngineerAssessment = models_module.EngineerAssessment
TaskRequest = models_module.TaskRequest
TaskStatus = models_module.TaskStatus
WorkItem = models_module.WorkItem
collect_assessments = coordination_module.collect_assessments
execution_waves = coordination_module.execution_waves
validate_execution_result = verification_module.validate_execution_result


class Gateway:
    def assess(self, role, task):
        return EngineerAssessment(role, "NO_CHANGE", "No change required.")

    def execute(self, item, task):
        return {"item_id": item.item_id, "status": "PASS", "evidence": ["test-fixture"]}

    def run_qa(self, role, task, execution):
        return {"status": "PASS", "evidence": ["qa-fixture"]}


class EngineTests(unittest.TestCase):
    def test_fixed_25(self):
        self.assertEqual(len(ENGINEER_ROLES), 25)
        self.assertEqual(
            ENGINEER_ROLES[-2:],
            ("QA Automation Engineer", "QA Testing Engineer"),
        )

    def test_all_assessments(self):
        self.assertEqual(
            len(collect_assessments(Gateway(), TaskRequest("test", "."))),
            25,
        )

    def test_dependency_waves(self):
        waves = execution_waves([
            WorkItem("a", "Backend Engineer", "A"),
            WorkItem("b", "Frontend Engineer", "B", ["a"]),
        ])
        self.assertEqual([[x.item_id for x in wave] for wave in waves], [["a"], ["b"]])

    def test_evidence_gate(self):
        with self.assertRaises(ValueError):
            validate_execution_result({"item_id": "x", "status": "PASS"}, "x")

    def test_no_gateway_blocked(self):
        result = IntelligentEngine().run(TaskRequest("test", "."), None)
        self.assertEqual(result.status, TaskStatus.BLOCKED)

    def test_no_change_flow_and_qa_order(self):
        result = IntelligentEngine().run(TaskRequest("test", "."), Gateway())
        self.assertEqual(result.status, TaskStatus.PASS)
        self.assertEqual(
            [item["role"] for item in result.qa],
            ["QA Automation Engineer", "QA Testing Engineer"],
        )


if __name__ == "__main__":
    unittest.main()
