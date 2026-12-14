import importlib
import unittest


inspect_system = importlib.import_module(
    "Intelligent System.Intelligent Engine.self_evaluation"
).inspect_system


class FakeGateway:
    def __init__(self, report):
        self.report = report
        self.calls = []

    def evaluate_system(self, workspace, scope):
        self.calls.append((workspace, scope))
        return self.report


class SelfEvaluationTests(unittest.TestCase):
    def test_valid_report_is_returned_and_engine_is_in_scope(self):
        report = {
            "status": "PASS",
            "findings": [
                {
                    "domain": "Architecture Engineer",
                    "summary": "Recovery workflow is incomplete.",
                    "severity": "HIGH",
                    "evidence": ["recovery/strategy.py"],
                }
            ],
            "evidence": ["Repository inspection completed."],
        }
        gateway = FakeGateway(report)

        result = inspect_system(gateway, "C:/workspace")

        self.assertEqual(result, report)
        self.assertEqual(gateway.calls[0][0], "C:/workspace")
        self.assertIn("Intelligent Engine itself", gateway.calls[0][1])

    def test_missing_gateway_capability_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "does not provide evaluate_system"):
            inspect_system(object(), "C:/workspace")

    def test_report_without_evidence_is_rejected(self):
        gateway = FakeGateway(
            {"status": "PASS", "findings": [], "evidence": []}
        )
        with self.assertRaisesRegex(ValueError, "non-empty inspection evidence"):
            inspect_system(gateway, "C:/workspace")

    def test_finding_must_have_domain_summary_severity_and_evidence(self):
        gateway = FakeGateway(
            {
                "status": "PASS",
                "findings": [{"domain": "Backend Engineer"}],
                "evidence": ["Inspection completed."],
            }
        )
        with self.assertRaisesRegex(ValueError, "missing required field"):
            inspect_system(gateway, "C:/workspace")


if __name__ == "__main__":
    unittest.main()
