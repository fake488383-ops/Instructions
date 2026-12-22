"""Unit tests for autonomous evolution discovery and capability helpers."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "Autonomous Evolution"

def load(name):
    spec = importlib.util.spec_from_file_location("evolution_" + name, ROOT / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class EvolutionCapabilityTests(unittest.TestCase):
    def test_discovery_requires_evidence(self):
        discovery = load("Capability_Discovery")
        with self.assertRaises(ValueError):
            discovery.discover([{"kind": "MISSING_FUNCTION", "gap": "gap", "evidence": []}])
        result = discovery.discover([{"kind": "MISSING_FUNCTION", "gap": "gap", "evidence": ["issue-1"]}])
        self.assertTrue(result["proposal_required"])
        self.assertFalse(result["implementation_performed"])

    def test_validation_requires_all_acceptance_checks(self):
        validation = load("Capability_Validation")
        proposal = {"acceptance_checks": ["unit", "regression"]}
        evidence = {"commands": ["python -m unittest"], "exit_code": 0,
                    "checks": [{"name": "unit", "status": "PASS"}], "artifacts": ["test.log"]}
        result = validation.validate(proposal, evidence)
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("ACCEPTANCE_CHECKS_INCOMPLETE", result["failures"])

    def test_integration_requires_both_qa_pass(self):
        integration = load("Capability_Integration")
        manifest = {"name": "Cap", "module": "cap", "version": "1.0",
                    "entrypoint": "run", "test_command": "python -m unittest", "source_hash": "a" * 64}
        result = integration.integration_gate({"status": "PASS"},
            {"QA Automation Engineer": "PASS"}, manifest)
        self.assertEqual(result["status"], "REJECTED")

    def test_monitoring_identifies_degraded_capabilities(self):
        monitoring = load("Capability_Monitoring")
        result = monitoring.evaluate([{"capability": "Cap", "observed_at": "2026-12-22T00:00:00Z",
                                       "status": "DEGRADED", "evidence": ["health-log"]}])
        self.assertEqual(result["recovery_candidates"], ["Cap"])

    def test_recovery_requires_inspectable_failure_evidence(self):
        recovery = load("Capability_Recovery")
        with self.assertRaises(ValueError):
            recovery.plan("Cap", {"summary": "failure"})
        result = recovery.plan("Cap", {"summary": "failure", "artifacts": ["error.log"]})
        self.assertFalse(result["execution_claimed"])

if __name__ == "__main__":
    unittest.main()
