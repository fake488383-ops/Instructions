"""Unit tests for autonomous Governance controller fail-closed behavior."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

GOVERNANCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOVERNANCE_ROOT))

from Engine.autonomous_controller import AutonomousGovernanceController, _load_roles


class AutonomousControllerTests(unittest.TestCase):
    def test_no_provider_adapter_is_blocked_not_connected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "Governance Engine" / "Adapters").mkdir(parents=True)
            result = AutonomousGovernanceController(root).self_check()
            self.assertEqual(result["overall_status"], "BLOCKED")
            self.assertFalse(result["connection"]["connected_providers"])
            self.assertEqual(result["smoke_test"]["status"], "NOT RUN")

    def test_role_loader_requires_exactly_35_complete_profiles(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for index in range(35):
                role = root / f"Engineer {index:02d}"
                role.mkdir()
                (role / "ENGINEER.md").write_text(f"# Engineer {index}", encoding="utf-8")
                (role / "CAPABILITY_PROFILE.json").write_text(
                    json.dumps({"engineer": role.name, "profile_id": f"role-{index}"}),
                    encoding="utf-8",
                )
            roles = _load_roles(root)
            self.assertEqual(len(roles), 35)
            self.assertEqual(roles[0]["role_id"], "Engineer 00")

    def test_role_loader_rejects_incomplete_roster(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            role = root / "Only Engineer"
            role.mkdir()
            (role / "ENGINEER.md").write_text("# Engineer", encoding="utf-8")
            (role / "CAPABILITY_PROFILE.json").write_text(
                json.dumps({"engineer": role.name}), encoding="utf-8"
            )
            with self.assertRaisesRegex(RuntimeError, "Expected exactly 35"):
                _load_roles(root)


if __name__ == "__main__":
    unittest.main()
