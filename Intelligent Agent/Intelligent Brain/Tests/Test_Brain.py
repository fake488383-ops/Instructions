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
        "commands": ["python -m pytest"],
        "exit_code": 0,
        "checks": [{"name": label + " checks", "status": "PASS"}],
        "artifacts": ["artifacts/" + label.replace(" ", "_") + ".log"],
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

    def assess_all(self, accepted=("Backend Engineer",)):
        result = None
        for name in brain.ENGINEERS:
            accept = name in accepted
            result = brain.assessment(
                self.task_id, name, "ACCEPT" if accept else "REJECT",
                "Domain review", "Implement API" if accept else ""
            )
        return result

    def test_exact_25_gate_and_no_early_implementation(self):
        for name in brain.ENGINEERS[:-1]:
            result = brain.assessment(self.task_id, name, "REJECT", "Outside domain")
        self.assertEqual(result["assessment_count"], 24)
        self.assertEqual(result["implementation_dispatch"], [])
        self.assertEqual(result["status"], "ASSESSMENT_PENDING")

    def test_duplicate_assessment_rejected(self):
        brain.assessment(self.task_id, "Backend Engineer", "ACCEPT", "Backend task", "API")
        with self.assertRaises(ValueError):
            brain.assessment(self.task_id, "Backend Engineer", "ACCEPT", "Again", "API")

    def test_free_text_cannot_be_pass_evidence(self):
        self.assess_all()
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Backend Engineer", "PASS", "tests passed")

    def test_rejected_engineer_cannot_implement(self):
        self.assess_all()
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Frontend Engineer", "PASS", proof("frontend"))

    def test_full_25_gate_and_sequential_independent_qa(self):
        result = self.assess_all()
        self.assertEqual(result["status"], "IMPLEMENTATION_READY")
        self.assertEqual(result["implementation_dispatch"], ["Backend Engineer"])
        result = brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        self.assertEqual(result["status"], "QA_AUTOMATION_PENDING")
        with self.assertRaises(ValueError):
            brain.qa_result(self.task_id, brain.QA_TEST, "PASS", proof("testing"))
        result = brain.qa_result(self.task_id, brain.QA_AUTO, "PASS", proof("automation"))
        self.assertEqual(result["status"], "QA_TESTING_PENDING")
        result = brain.qa_result(self.task_id, brain.QA_TEST, "PASS", proof("independent testing"))
        self.assertEqual(result["status"], "TASK_PASS")

    def test_qa_failure_assigns_repair_and_resets_both_qa_gates(self):
        self.assess_all()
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

    def test_qa_failure_requires_accepted_repair_owner(self):
        self.assess_all()
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        with self.assertRaises(ValueError):
            brain.qa_result(
                self.task_id, brain.QA_AUTO, "FAIL", proof("automation failure"), "Frontend Engineer"
            )

    def test_all_reject_is_blocked(self):
        result = self.assess_all(accepted=())
        self.assertEqual(result["status"], "BLOCKED_NO_APPLICABLE_ENGINEER")
        self.assertEqual(result["implementation_dispatch"], [])

    def test_assessment_stores_domain_findings(self):
        brain.assessment(self.task_id, "Backend Engineer", "ACCEPT", "Backend task", "API",
                         ["API endpoint required"], ["Input validation risk"],
                         ["Database schema"], ["Add request validation"])
        stored = brain.status(self.task_id)["assessments"]["Backend Engineer"]
        self.assertEqual(stored["findings"], ["API endpoint required"])
        self.assertEqual(stored["risks"], ["Input validation risk"])

    def test_completion_report_is_structured(self):
        result = brain.report(self.task_id)
        self.assertEqual(result["completion_table"][0]["result"], "0/25")
        self.assertEqual(result["status"], "ASSESSMENT_PENDING")

    def test_assessment_gate_cannot_be_skipped(self):
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))


if __name__ == "__main__":
    unittest.main()
