import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("brain", Path(__file__).resolve().parents[1] / "Runtime" / "Brain.py")
brain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(brain)

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        brain.RUNTIME_DIR = Path(self.tmp.name)
        brain.DB_PATH = brain.RUNTIME_DIR / "test.sqlite3"

    def tearDown(self):
        self.tmp.cleanup()

    def test_25_assessments_gate_and_dual_qa(self):
        task = brain.start("Backend API", "")
        tid = task["task_id"]
        self.assertEqual(len(task["dispatch"]), 25)
        for name in brain.ENGINEERS:
            accepted = name == "Backend Engineer"
            result = brain.assessment(tid, name, "ACCEPT" if accepted else "REJECT",
                "Domain review", "API endpoint" if accepted else "")
        self.assertEqual(result["status"], "IMPLEMENTATION_READY")
        self.assertEqual(result["implementation_dispatch"], ["Backend Engineer"])
        brain.engineer_result(tid, "Backend Engineer", "PASS", "Build and unit tests passed")
        result = brain.qa_result(tid, brain.QA_AUTO, "PASS", "Automation report passed")
        self.assertEqual(result["status"], "QA_TESTING_PENDING")
        result = brain.qa_result(tid, brain.QA_TEST, "PASS", "Independent QA passed")
        self.assertEqual(result["status"], "TASK_PASS")

if __name__ == "__main__":
    unittest.main()
