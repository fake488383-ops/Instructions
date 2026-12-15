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
build_plan = coordination_module.build_plan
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
                "checks_executed": [{
                    "name": "unit",
                    "command": "python -m unittest",
                    "exit_code": 0,
                    "status": "PASS",
                }],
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
                "discovery_evidence": [
                    "No application project or runnable artifact exists in the inspected workspace."
                ],
            },
        }


class FailedRecoveryGateway(Gateway):
    def assess(self, role, task):
        if role == "Backend Engineer":
            return EngineerAssessment(
                role,
                "ACTION",
                "Backend change required.",
                actions=[{"description": "Implement backend change."}],
            )
        return super().assess(role, task)

    def execute(self, item, task):
        raise RuntimeError("simulated persistent execution failure")

    def recover(self, payload):
        return {"status": "BLOCKED", "reason": "Recovery could not safely repair the failure."}


class EngineTests(unittest.TestCase):
    def test_fixed_25(self):
        self.assertEqual(len(ENGINEER_ROLES), 25)
        self.assertEqual(
            ENGINEER_ROLES[-2:],
            ("QA Automation Engineer", "QA Testing Engineer"),
        )

    def test_all_assessments(self):
        self.assertEqual(len(collect_assessments(Gateway(), TaskRequest("test", "."))), 25)

    def test_dependency_waves(self):
        waves = execution_waves([
            WorkItem("a", "Backend Engineer", "A"),
            WorkItem("b", "Frontend Engineer", "B", ["a"]),
        ])
        self.assertEqual(
            [[item.item_id for item in wave] for wave in waves],
            [["a"], ["b"]],
        )

    def test_role_level_dependencies_expand_to_work_items(self):
        assessments = [
            EngineerAssessment(role, "NO_CHANGE", "No change.")
            for role in ENGINEER_ROLES
        ]
        assessments[3] = EngineerAssessment(
            "Backend Engineer",
            "ACTION",
            "Backend work required.",
            actions=[
                {"description": "API"},
                {"description": "Service"},
            ],
        )
        assessments[9] = EngineerAssessment(
            "Frontend Engineer",
            "ACTION",
            "Frontend work required.",
            actions=[{"description": "UI", "depends_on": ["Backend Engineer"]}],
        )
        plan = build_plan(assessments)
        frontend_item = next(item for item in plan if item.owner == "Frontend Engineer")
        self.assertEqual(
            frontend_item.depends_on,
            ["Backend Engineer:1", "Backend Engineer:2"],
        )
        waves = execution_waves(plan)
        self.assertEqual(len(waves), 2)

    def test_action_without_work_items_is_rejected(self):
        assessments = [
            EngineerAssessment(role, "NO_CHANGE", "No change.")
            for role in ENGINEER_ROLES
        ]
        assessments[0] = EngineerAssessment(
            "Architecture Engineer",
            "ACTION",
            "Change required but no action supplied.",
        )
        with self.assertRaises(ValueError):
            build_plan(assessments)

    def test_unknown_dependency_is_rejected(self):
        with self.assertRaises(ValueError):
            execution_waves([
                WorkItem("a", "Backend Engineer", "A", ["missing-item"]),
            ])

    def test_dependency_cycle_is_rejected(self):
        with self.assertRaises(ValueError):
            execution_waves([
                WorkItem("a", "Backend Engineer", "A", ["b"]),
                WorkItem("b", "Frontend Engineer", "B", ["a"]),
            ])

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

    def test_recovery_failure_returns_blocked_not_dictionary_raise(self):
        result = IntelligentEngine().run(
            TaskRequest("recovery-test", "."),
            FailedRecoveryGateway(),
        )
        self.assertEqual(result.status, TaskStatus.BLOCKED)
        self.assertTrue(any("did not complete" in blocker for blocker in result.blockers))
        self.assertFalse(any("exceptions must derive from BaseException" in blocker for blocker in result.blockers))

    def test_qa_pass_requires_role_specific_evidence(self):
        with self.assertRaises(ValueError):
            run_final_qa(MissingQAEvidenceGateway(), TaskRequest("test", "."), [])

    def test_non_application_task_can_pass_with_discovery_evidence(self):
        result = IntelligentEngine().run(TaskRequest("docs-only", "."), NonApplicationGateway())
        self.assertEqual(result.status, TaskStatus.PASS)
        self.assertEqual(
            result.qa[-1]["application_verification"]["status"],
            "NOT_APPLICABLE",
        )


if __name__ == "__main__":
    unittest.main()
