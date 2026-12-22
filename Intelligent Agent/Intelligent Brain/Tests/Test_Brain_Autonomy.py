"""Structural tests for the Intelligent Brain autonomous identity contract."""
import json
import unittest
from pathlib import Path

BRAIN_DIR = Path(__file__).resolve().parents[1]


class BrainAutonomyIdentityTests(unittest.TestCase):
    def test_instruction_and_capability_profile_exist(self):
        instruction = BRAIN_DIR / "Identity" / "Instruction.md"
        profile = BRAIN_DIR / "Identity" / "Capabilities.json"
        self.assertTrue(instruction.is_file())
        self.assertTrue(profile.is_file())
        self.assertIn("25/25", instruction.read_text(encoding="utf-8"))

    def test_capability_profile_preserves_boundaries_and_gates(self):
        profile = json.loads(
            (BRAIN_DIR / "Identity" / "Capabilities.json").read_text(encoding="utf-8")
        )
        self.assertEqual(profile["identity"]["name"], "Intelligent Brain")
        self.assertTrue(profile["safety"]["no_25_of_25_gate_bypass"])
        self.assertTrue(profile["safety"]["no_self_granted_permissions"])
        self.assertIn("QA Automation Engineer", profile["workflow_gates"]["final_qa"])
        self.assertIn("QA Testing Engineer", profile["workflow_gates"]["final_qa"])
        self.assertIn("AGENTS.md", profile["safety"]["protected_paths"])

    def test_declared_runtime_interfaces_exist(self):
        profile = json.loads(
            (BRAIN_DIR / "Identity" / "Capabilities.json").read_text(encoding="utf-8")
        )
        for interface in profile["capability_interfaces"]:
            self.assertTrue(
                (BRAIN_DIR / interface["path"]).is_file(),
                msg=f"Missing runtime interface: {interface['path']}",
            )


if __name__ == "__main__":
    unittest.main()
