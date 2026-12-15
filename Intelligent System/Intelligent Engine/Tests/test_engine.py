import importlib
import unittest

engine_module = importlib.import_module("Intelligent System.Intelligent Engine.engine")
models_module = importlib.import_module("Intelligent System.Intelligent Engine.models")
coordination_module = importlib.import_module("Intelligent System.Intelligent Engine.Coordination")
verification_module = importlib.import_module("Intelligent System.Intelligent Engine.Verification")
qa_module = importlib.import_module("Intelligent System.Intelligent Engine.QualityAssurance.lifecycle")

IntelligentEngine = engine_module.IntelligentEngine
ENGINEER_ROLES = models_module.ENGINEER_ROLES
EngineerAssessment = models_module.EngineerAssessment
TaskRequest = models_module.TaskRequest
TaskStatus = models_module.TaskStatus
WorkItem = models_module.WorkItem
collect_assessments = coordination_module.collect_assessments
execution_waves = coordination_module.execution_waves
validate_execution_result = verification_module.validate_execution_result
run_final_qa = qa_module.run_final_qa


class Gateway:
    def assess(self, role, task):
        return EngineerAssessment(role, "NO_CHANGE", "No change required.")

    def execute(self, item, task):
        return {"item_id": item.item_id, "status": "PASS", "evidence": ["test-fixture"]}

    def run_qa(self, role, task, execution):
        if role == "QA Automation Engineer":
            return {
                "status": "PASS",
                "summary": "Automated checks passed.",
                "checks_executed": [{"name": "unit", "command": "python -m unittest", "exit_code": 0, "status": "PASS"}],
                "evidence": ["unit-test-output"],
            }
        return {
            "status": "PASS",
            "summary": "Application QA passed.",
            "checks_executed": [{"name": "manual-smoke", "status": "PASS"}],
            "evidence": ["manual-test-notes"],
            "application_verification": {
                "status": "PASS",
                "artifact_path": "build/App.exe",
                "launch_result": "PASS",
                "workflows_exercised": ["application startup", "primary user workflow"],
                "evidence": ["gui-test-log"],
            },
        }


class MissingQAEvidenceGateway(Gateway):
    def run_qa(self, role, task, execution):
        return {"status": "PASS", "summary": "Claimed pass.", "evidence": ["unsupported"]}


class NonApplicationGateway(Gateway):
    def run_qa(self, role, task, execution):
        if role == "QA Automation Engineer":
            return super().run_qa(role, task, execution)
        return {
            "status": "PASS",
            "summary": "No runnable application is part of this task.",
            "checks_executed": [{"name": "workspace-discovery", "status": "PASS"}],
            "evidence": ["workspace-file-inventory"],
            "application_verification": {
                "status": "NOT_APPLICABLE",
                "reason": "Task changes only documentation and Python framework metadata.",
                "discovery_evidence": ["No application project or runnable artifact exists in the inspected workspace."],
            },
        }



class BlockedGateway(Gateway):
    def assess(self, role, task):
        if role == "Backend Engineer":
            return EngineerAssessment(role, "BLOCKED", "Required backend environment is unavailable.")
        return super().assess(role, task)


class RecoverableQAGateway(Gateway):
    def __init__(self):
        self.qa_attempts = 0
        self.recovery_calls = 0

    def run_qa(self, role, task, execution):
        if role == "QA Automation Engineer":
            self.qa_attempts += 1
            if self.qa_attempts == 1:
                return {"status": "FAIL", "summary": "First test run failed.", "evidence": ["failed-test-log"]}
        return super().run_qa(role, task, execution)

    def recover(self, context):
        self.recovery_calls += 1
        self.asserted_context = context
        return {"status": "RECOVERED", "evidence": ["repair-commit", "retest-requested"]}


class EngineTests(unittest.TestCase):
    def test_fixed_25(self):
        self.assertEqual(len(ENGINEER_ROLES), 25)
        self.assertEqual(ENGINEER_ROLES[-2:], ("QA Automation Engineer", "QA Testing Engineer"))

    def test_all_assessments(self):
        self.assertEqual(len(collect_assessments(Gateway(), TaskRequest("test", "."))), 25)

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

    def test_blocked_engineer_assessment_cannot_pass(self):
        result = IntelligentEngine().run(TaskRequest("blocked", "."), BlockedGateway())
        self.assertEqual(result.status, TaskStatus.BLOCKED)
        self.assertTrue(any("Backend Engineer" in item for item in result.blockers))
        self.assertEqual(result.qa, [])

    def test_qa_failure_gets_one_evidence_backed_repair_and_retest(self):
        gateway = RecoverableQAGateway()
        result = IntelligentEngine().run(TaskRequest("repair-qa", "."), gateway)
        self.assertEqual(result.status, TaskStatus.PASS)
        self.assertEqual(gateway.recovery_calls, 1)
        self.assertEqual(gateway.qa_attempts, 2)
        self.assertTrue(any(event["type"] == "QA_FAILURE_RECOVERED" for event in result.events))

    def test_no_change_flow_and_qa_order(self):
        result = IntelligentEngine().run(TaskRequest("test", "."), Gateway())
        self.assertEqual(result.status, TaskStatus.PASS)
        self.assertEqual([item["role"] for item in result.qa], ["QA Automation Engineer", "QA Testing Engineer"])

    def test_qa_pass_requires_role_specific_evidence(self):
        with self.assertRaises(ValueError):
            run_final_qa(MissingQAEvidenceGateway(), TaskRequest("test", "."), [])

    def test_non_application_task_can_pass_with_discovery_evidence(self):
        result = IntelligentEngine().run(TaskRequest("docs-only", "."), NonApplicationGateway())
        self.assertEqual(result.status, TaskStatus.PASS)
        self.assertEqual(result.qa[-1]["application_verification"]["status"], "NOT_APPLICABLE")


if __name__ == "__main__":
    unittest.main()
