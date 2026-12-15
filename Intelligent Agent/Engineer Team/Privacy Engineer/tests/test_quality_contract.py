import unittest

from verification import verify_result


class QualityContractTests(unittest.TestCase):
    def test_domain_engine_pass_requires_own_self_test(self):
        result = {
            "status": "PASS",
            "summary": "Domain work completed",
            "checks_executed": ["unit tests"],
            "evidence": ["artifacts/unit-test-results.txt"],
            "self_test": {
                "outcome": "PASS",
                "checks": ["unit tests"],
                "evidence": ["artifacts/unit-test-results.txt"],
            },
        }
        self.assertTrue(verify_result(result, "Backend Engineer")["valid"])

    def test_domain_engine_pass_without_self_test_is_rejected(self):
        result = {
            "status": "PASS",
            "summary": "Domain work completed",
            "checks_executed": ["unit tests"],
            "evidence": ["artifacts/unit-test-results.txt"],
        }
        with self.assertRaises(ValueError):
            verify_result(result, "Backend Engineer")

    def test_automation_qa_requires_automated_final_qa(self):
        result = {
            "status": "PASS",
            "summary": "Automated final QA passed",
            "checks_executed": ["pytest regression suite"],
            "evidence": ["artifacts/pytest.xml"],
            "final_qa": {
                "kind": "AUTOMATED_FINAL_QA",
                "outcome": "PASS",
                "checks": ["pytest regression suite"],
                "evidence": ["artifacts/pytest.xml"],
            },
        }
        self.assertTrue(verify_result(result, "QA Automation Engineer")["valid"])

    def test_manual_qa_requires_manual_final_qa(self):
        result = {
            "status": "PASS",
            "summary": "Manual final QA passed",
            "checks_executed": ["launch and UI workflow"],
            "evidence": ["artifacts/ui-test-notes.txt"],
            "final_qa": {
                "kind": "MANUAL_FINAL_QA",
                "outcome": "PASS",
                "checks": ["launch and UI workflow"],
                "evidence": ["artifacts/ui-test-notes.txt"],
            },
        }
        self.assertTrue(verify_result(result, "QA Testing Engineer")["valid"])


if __name__ == "__main__":
    unittest.main()
