"""Unit tests for the evidence-gated Brain self-evolution lifecycle."""
import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "Evolution_Manager.py"
SPEC = importlib.util.spec_from_file_location("brain_evolution_manager_test", MODULE_PATH)
manager = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(manager)

class EvolutionManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        manager.BRAIN_DIR = root
        manager.DB_PATH = root / "Runtime" / "brain_evolution.sqlite3"
        manager.REGISTRY_PATH = root / "Capabilities" / "Registry.json"
        self.capability_source = root / "Autonomous Evolution" / "Capabilities" / "TestCapability.py"
        self.capability_source.parent.mkdir(parents=True, exist_ok=True)
        self.capability_source.write_text('CAPABILITY = "TestCapability"\\nDOMAIN = "Intelligent Brain"\\ndef run():\\n    return {"ok": True}\\n', encoding="utf-8")
        self.source_hash = hashlib.sha256(self.capability_source.read_bytes()).hexdigest()
        self.proposal = manager.propose_capability(
            "TestCapability", "Evidence-backed gap", "Adds a verified test capability",
            "Backend Engineer", ["Intelligent Agent/Intelligent Brain/Autonomous Evolution/Capabilities/TestCapability.py"],
            ["unit_test", "regression_test"], ["test-log.txt"]
        )

    def tearDown(self):
        self.temp.cleanup()

    def _assessments(self):
        names = sorted(manager.DOMAIN_ENGINEERS | manager.QA_ENGINEERS)
        return [{"engineer": name, "decision": "APPLICABLE" if name == "Backend Engineer" else "NOT_APPLICABLE",
                 "reason": "Owns implementation" if name == "Backend Engineer" else "No direct implementation scope"}
                for name in names]

    def _advance_to_qa(self):
        request_id = self.proposal["request_id"]
        manager.record_assessments(request_id, self._assessments())
        manager.mark_implementation_started(request_id, "ide-agent-run-001")
        manager.record_validation(request_id, {
            "commands": ["python -m unittest"], "exit_code": 0,
            "checks": [{"name": "unit_test", "status": "PASS"}, {"name": "regression_test", "status": "PASS"}],
            "artifacts": ["test-log.txt"]
        })
        return request_id

    def test_requires_exactly_25_assessments(self):
        with self.assertRaises(ValueError):
            manager.record_assessments(self.proposal["request_id"], self._assessments()[:-1])

    def test_high_risk_evolution_requires_explicit_approval(self):
        proposal = manager.propose_capability(
            "HighRiskCapability", "Evidence-backed high-risk gap", "Changes a sensitive Brain capability",
            "Security Engineer", ["Intelligent Agent/Intelligent Brain/Autonomous Evolution/Capabilities/HighRiskCapability.py"],
            ["unit_test"], ["security-review"], risk_level="HIGH"
        )
        result = manager.record_assessments(proposal["request_id"], [
            {"engineer": name, "decision": "APPLICABLE" if name == "Security Engineer" else "NOT_APPLICABLE",
             "reason": "Owns security implementation" if name == "Security Engineer" else "No direct implementation scope"}
            for name in sorted(manager.DOMAIN_ENGINEERS | manager.QA_ENGINEERS)
        ])
        self.assertEqual(result["status"], "BLOCKED")
        approved = manager.approve_high_risk(proposal["request_id"], "owner-approved-change-001")
        self.assertEqual(approved["status"], "IMPLEMENTATION_READY")

    def test_protected_agents_file_is_rejected(self):
        with self.assertRaises(ValueError):
            manager.propose_capability("ProtectedChange", "reason", "behavior", "Backend Engineer",
                ["AGENTS.md"], ["test"], ["evidence"])

    def test_failed_validation_can_be_repaired_and_retested(self):
        request_id = self.proposal["request_id"]
        manager.record_assessments(request_id, self._assessments())
        manager.mark_implementation_started(request_id, "ide-agent-run-001")
        failed = manager.record_validation(request_id, {
            "result": "FAIL", "commands": ["python -m unittest"], "exit_code": 1,
            "checks": [{"name": "unit_test", "status": "FAIL"}, {"name": "regression_test", "status": "PASS"}],
            "artifacts": ["failed-test-log.txt"]
        })
        self.assertEqual(failed["status"], "IMPLEMENTATION_IN_PROGRESS")
        passed = manager.record_validation(request_id, {
            "result": "PASS", "commands": ["python -m unittest"], "exit_code": 0,
            "checks": [{"name": "unit_test", "status": "PASS"}, {"name": "regression_test", "status": "PASS"}],
            "artifacts": ["passed-test-log.txt"]
        })
        self.assertEqual(passed["status"], "QA_PENDING")
        self.assertEqual(len(passed["validation_attempts"]), 2)

    def test_cannot_integrate_before_both_qa_pass(self):
        request_id = self._advance_to_qa()
        manifest = {"name": "TestCapability", "module": "Autonomous Evolution/Capabilities/TestCapability.py", "version": "1.0.0",
                    "entrypoint": "run", "test_command": "python -m unittest", "source_hash": self.source_hash}
        with self.assertRaises(ValueError):
            manager.integrate(request_id, manifest)

    def test_full_lifecycle_requires_both_independent_qa(self):
        request_id = self._advance_to_qa()
        evidence = {"commands": ["python -m unittest"], "exit_code": 0,
                    "checks": [{"name": "qa", "status": "PASS"}], "artifacts": ["qa.log"]}
        manager.record_qa(request_id, "QA Automation Engineer", "PASS", evidence)
        manager.record_qa(request_id, "QA Testing Engineer", "PASS", evidence)
        manifest = {"name": "TestCapability", "module": "capability", "version": "1.0.0",
                    "entrypoint": "run", "test_command": "python -m unittest", "source_hash": "sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"}
        result = manager.integrate(request_id, manifest)
        self.assertEqual(result["status"], "ACTIVE")
        self.assertEqual(manager.capability_status()["active_capabilities"][0]["name"], "TestCapability")

if __name__ == "__main__":
    unittest.main()
