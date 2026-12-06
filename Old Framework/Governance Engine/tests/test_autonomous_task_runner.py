import sys
from pathlib import Path
import unittest

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from Execution.autonomous_task_runner import AutonomousTaskRunner, _structured_output


class AutonomousTaskRunnerTests(unittest.TestCase):
    def test_structured_output_accepts_json_and_wrapped_payload(self):
        self.assertEqual(_structured_output('{"status":"PASS","summary":"done"}')["status"], "PASS")
        self.assertEqual(
            _structured_output({"output": {"status": "PASS", "summary": "done"}})["summary"],
            "done",
        )

    def test_unstructured_output_is_not_accepted_as_evidence(self):
        with self.assertRaises(ValueError):
            _structured_output("I finished everything and all tests passed.")

    def test_implementation_requires_acceptance_criteria(self):
        valid, errors = AutonomousTaskRunner._valid_engineer_result({
            "status": "PASS", "summary": "Implemented feature",
            "acceptance_criteria": [{"criterion_id": "AC-1", "description": "Feature works"}],
        })
        self.assertTrue(valid, errors)
        invalid, errors = AutonomousTaskRunner._valid_engineer_result({
            "status": "PASS", "summary": "Implemented feature",
        })
        self.assertFalse(invalid)
        self.assertTrue(any("acceptance_criteria" in item for item in errors))

    def test_qa_requires_real_test_execution_and_criterion_evidence(self):
        payload = {
            "status": "PASS",
            "summary": "Independent QA passed",
            "checks": [{
                "status": "PASS", "command_or_test_id": "pytest",
                "started_at": "2026-12-06T00:00:00Z",
                "finished_at": "2026-12-06T00:00:01Z",
                "exit_status": 0, "stdout_or_artifact_reference": "artifact://qa-log",
            }],
            "defects": [],
            "acceptance_criteria": [{
                "criterion_id": "AC-1", "verdict": "PASS",
                "evidence_reference": "artifact://qa-log", "verifier": "QA Testing Engineer",
            }],
        }
        valid, errors = AutonomousTaskRunner._valid_engineer_result(payload, qa=True)
        self.assertTrue(valid, errors)
        payload["checks"][0]["exit_status"] = 1
        valid, errors = AutonomousTaskRunner._valid_engineer_result(payload, qa=True)
        self.assertFalse(valid)
        self.assertTrue(any("exit_status" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
