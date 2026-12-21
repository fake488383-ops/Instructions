"""Tests for the unified Autonomous Cognitive Architecture."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME))
from CognitiveArchitecture import ARCHITECTURE_NAME, CORE_CAPABILITIES, CognitiveArchitecture


class CognitiveArchitectureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.architecture = CognitiveArchitecture(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_one_architecture_contains_all_core_capabilities(self):
        result = self.architecture.status()
        self.assertEqual(result["architecture"], ARCHITECTURE_NAME)
        ids = {item["id"] for item in result["core_capabilities"]}
        self.assertIn("self_repair", ids)
        self.assertIn("self_evolution", ids)
        self.assertIn("autonomous_reasoning", ids)
        self.assertEqual(len(ids), len(CORE_CAPABILITIES))

    def test_new_capability_starts_as_proposal_not_active(self):
        result = self.architecture.propose_capability(
            "advanced_diagnostics", "Advanced Diagnostics",
            "Diagnose complex runtime failures.",
            ["Repeated diagnostic failures in verified task reports."],
            "Implement a bounded diagnostic module through the authorized IDE agent.",
            ["Focused diagnostic tests", "Full Brain regression", "Independent QA"],
            "Restore the pre-change checkpoint.",
        )
        self.assertEqual(result["status"], "PROPOSED")
        self.assertEqual(result["proposal"]["state"], "PROPOSED")
        self.assertNotIn("advanced_diagnostics",
                         {item["id"] for item in self.architecture.status()["registered_capabilities"]})

    def test_capability_activation_requires_all_four_pass_gates(self):
        proposal = self.architecture.propose_capability(
            "advanced_diagnostics", "Advanced Diagnostics", "Diagnose failures.",
            ["Evidence of a missing diagnostic ability."], "Authorized implementation.",
            ["Focused tests"], "Rollback checkpoint",
        )["proposal"]
        passing = {"status": "PASS", "evidence": "Verified test output and exit code 0."}
        result = self.architecture.activate_capability(
            proposal["proposal_id"], "Runtime/AdvancedDiagnostics.py",
            passing, passing, passing, passing, "checkpoint:before-change",
        )
        self.assertEqual(result["status"], "ACTIVATED")
        self.assertEqual(result["capability"]["state"], "ACTIVE")

    def test_failed_qa_prevents_activation(self):
        proposal = self.architecture.propose_capability(
            "advanced_diagnostics", "Advanced Diagnostics", "Diagnose failures.",
            ["Evidence of a missing diagnostic ability."], "Authorized implementation.",
            ["Focused tests"], "Rollback checkpoint",
        )["proposal"]
        passing = {"status": "PASS", "evidence": "Verified evidence."}
        failing = {"status": "FAIL", "evidence": "QA regression found a defect."}
        with self.assertRaises(PermissionError):
            self.architecture.activate_capability(
                proposal["proposal_id"], "Runtime/AdvancedDiagnostics.py",
                passing, passing, failing, passing, "checkpoint:before-change",
            )

    def test_protected_governance_cannot_be_proposed_for_evolution(self):
        with self.assertRaises(PermissionError):
            self.architecture.propose_capability(
                "permission_override", "Permission Override", "Change permission boundaries.",
                ["Evidence"], "Approach", ["Tests"], "Rollback",
            )


if __name__ == "__main__":
    unittest.main()
