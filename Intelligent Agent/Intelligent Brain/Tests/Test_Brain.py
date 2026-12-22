import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "brain_under_test", Path(__file__).resolve().parents[1] / "Runtime" / "Brain.py"
)
brain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(brain)


def proof(label):
    return {
        "summary": label,
        "commands": ["python -m unittest"],
        "exit_code": 0,
        "checks": [{"name": label + " checks", "status": "PASS"}],
        "artifacts": ["artifacts/" + label.replace(" ", "_") + ".log"],
    }


def plan(files, dependencies=None):
    return {
        "planned_files": files,
        "execution_dependencies": dependencies or [],
    }


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        brain.RUNTIME_DIR = root / "Runtime"
        brain.DB_PATH = brain.RUNTIME_DIR / "test.sqlite3"
        brain.TEAM_DIR = root / "Engineer Team"
        brain.TEAM_DIR.mkdir(parents=True)
        for name in brain.ENGINEERS:
            (brain.TEAM_DIR / brain.FOLDER_MAP.get(name, name)).mkdir()
        self.task_id = brain.start("Backend API task")["task_id"]

    def tearDown(self):
        self.tmp.cleanup()

    def assess_all(self, applicable=("Backend Engineer",), review=(brain.QA_AUTO, brain.QA_TEST), plans=None):
        plans = plans or {"Backend Engineer": plan(["Backend/api.py"])}
        result = None
        for name in brain.ENGINEERS:
            if name in applicable:
                result = brain.assessment(
                    self.task_id, name, "APPLICABLE", "Domain implementation required",
                    "Implement the domain deliverable", technical_plan=plans.get(name)
                )
            elif name in review:
                result = brain.assessment(
                    self.task_id, name, "REVIEW_ONLY", "Review this task from QA perspective",
                    "Assess QA scope"
                )
            else:
                result = brain.assessment(
                    self.task_id, name, "NOT_APPLICABLE", "No work in this domain"
                )
        return result

    def test_exact_25_gate_blocks_early_clearance_and_implementation(self):
        for name in brain.ENGINEERS[:-1]:
            brain.assessment(self.task_id, name, "NOT_APPLICABLE", "Outside domain")
        with self.assertRaises(ValueError):
            brain.authorize_deliverable(self.task_id, "Backend Engineer")
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))

    def test_duplicate_assessment_rejected(self):
        brain.assessment(self.task_id, "Backend Engineer", "APPLICABLE",
                         "Backend task", "API", technical_plan=plan(["Backend/api.py"]))
        with self.assertRaises(ValueError):
            brain.assessment(self.task_id, "Backend Engineer", "APPLICABLE",
                             "Again", "API", technical_plan=plan(["Backend/api.py"]))

    def test_applicable_requires_engineer_owned_plan(self):
        with self.assertRaises(ValueError):
            brain.assessment(self.task_id, "Backend Engineer", "APPLICABLE", "Backend task", "API")

    def test_implementation_requires_ready_to_start_clearance(self):
        self.assess_all()
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))

    def test_full_workflow_and_sequential_independent_qa(self):
        result = self.assess_all()
        self.assertEqual(result["assessment_count"], 25)
        self.assertEqual(result["status"], "IMPLEMENTATION_READY")
        self.assertEqual(result["implementation_dispatch"], ["Backend Engineer"])
        self.assertEqual(brain.authorize_deliverable(self.task_id, "Backend Engineer")["status"], "READY_TO_START")
        result = brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        self.assertEqual(result["status"], "QA_AUTOMATION_PENDING")
        with self.assertRaises(ValueError):
            brain.qa_result(self.task_id, brain.QA_TEST, "PASS", proof("testing"))
        result = brain.qa_result(self.task_id, brain.QA_AUTO, "PASS", proof("automation"))
        self.assertEqual(result["status"], "QA_TESTING_PENDING")
        result = brain.qa_result(self.task_id, brain.QA_TEST, "PASS", proof("independent testing"))
        self.assertEqual(result["status"], "TASK_PASS")

    def test_dependency_waits_then_receives_clearance(self):
        plans = {
            "Backend Engineer": plan(["Backend/api.py"]),
            "Database Engineer": plan(["Database/schema.sql"], ["Backend Engineer"]),
        }
        self.assess_all(applicable=("Backend Engineer", "Database Engineer"), plans=plans)
        result = brain.authorize_deliverable(self.task_id, "Database Engineer")
        self.assertEqual(result["status"], "WAITING_DEPENDENCY")
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        result = brain.authorize_deliverable(self.task_id, "Database Engineer")
        self.assertEqual(result["status"], "READY_TO_START")

    def test_overlapping_planned_files_rejected(self):
        plans = {
            "Backend Engineer": plan(["shared/config.json"]),
            "Database Engineer": plan(["shared/config.json"]),
        }
        self.assess_all(applicable=("Backend Engineer", "Database Engineer"), plans=plans)
        with self.assertRaises(ValueError):
            brain.authorize_deliverable(self.task_id, "Backend Engineer")

    def test_qa_failure_assigns_repair_and_resets_both_qa_gates(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        result = brain.qa_result(
            self.task_id, brain.QA_AUTO, "FAIL", proof("automation failure"), "Backend Engineer"
        )
        self.assertEqual(result["status"], "REPAIR_REQUIRED")
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Frontend Engineer", "PASS", proof("wrong owner"))
        result = brain.engineer_result(
            self.task_id, "Backend Engineer", "PASS", proof("backend repaired")
        )
        self.assertEqual(result["status"], "QA_AUTOMATION_PENDING")
        state = brain.status(self.task_id)
        self.assertEqual(state["qa"][brain.QA_TEST]["status"], "PENDING")

    def test_qa_failure_requires_applicable_repair_owner(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        with self.assertRaises(ValueError):
            brain.qa_result(
                self.task_id, brain.QA_AUTO, "FAIL", proof("automation failure"), "Frontend Engineer"
            )

    def test_all_not_applicable_is_blocked(self):
        result = self.assess_all(applicable=(), review=())
        self.assertEqual(result["status"], "BLOCKED_NO_APPLICABLE_ENGINEER")
        self.assertEqual(result["implementation_dispatch"], [])

    def test_review_only_and_not_applicable_are_distinct(self):
        self.assess_all()
        state = brain.status(self.task_id)
        self.assertEqual(state["assessments"][brain.QA_AUTO]["decision"], "REVIEW_ONLY")
        self.assertEqual(state["assessments"]["Frontend Engineer"]["decision"], "NOT_APPLICABLE")

    def test_completion_report_is_structured_and_color_coded(self):
        self.assess_all()
        result = brain.report(self.task_id)
        colors = {row["item"]: row.get("color") for row in result["completion_table"]}
        self.assertEqual(colors["APPLICABLE"], "green")
        self.assertEqual(colors["REVIEW_ONLY"], "blue")
        self.assertEqual(colors["NOT_APPLICABLE"], "grey")
        self.assertEqual(result["status"], "IMPLEMENTATION_READY")


if __name__ == "__main__":
    unittest.main()
