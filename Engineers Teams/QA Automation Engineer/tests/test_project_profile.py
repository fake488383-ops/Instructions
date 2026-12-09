"""Regression checks for the canonical Agentic AI project constraints."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ENGINEERS_ROOT = Path(__file__).resolve().parents[2]
INTELLIGENT_SYSTEM_ROOT = ENGINEERS_ROOT.parent
REPOSITORY_ROOT = INTELLIGENT_SYSTEM_ROOT.parent


class ProjectProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profile = json.loads(
            (ENGINEERS_ROOT / "PROJECT_PROFILE.json").read_text(encoding="utf-8")
        )
        cls.agent_instructions = (REPOSITORY_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        cls.role_map = (ENGINEERS_ROOT / "AGENTIC_AI_ENGINEERING_MAP.md").read_text(encoding="utf-8")
        cls.engineering_readme = (ENGINEERS_ROOT / "README.md").read_text(encoding="utf-8")
        cls.workflow = (
            REPOSITORY_ROOT / ".github" / "workflows" / "quality-gate.yml"
        ).read_text(encoding="utf-8")

    def test_project_identity_is_unambiguous(self):
        self.assertEqual(self.profile["project"]["name"], "Agentic AI")
        self.assertEqual(self.profile["project"]["assistant_name"], "OMNIXX")

    def test_windows_is_the_only_current_ci_target(self):
        development = self.profile["development"]
        self.assertEqual(development["primary_os"], "Windows 11")
        self.assertEqual(development["ci_runner"], "windows-latest")
        self.assertFalse(development["linux_ci"])
        self.assertIn("runs-on: windows-latest", self.workflow)
        self.assertNotIn("ubuntu-latest", self.workflow)
        self.assertNotIn("matrix.os", self.workflow)

    def test_application_stack_matches_approved_architecture(self):
        stack = self.profile["application_stack"]
        self.assertEqual(stack["framework"], "Qt 6")
        self.assertEqual(stack["rendering"], "Qt WebEngine")
        self.assertEqual(stack["application_backend"]["language"], "C++")
        self.assertEqual(stack["ai_layer"]["language"], "Python")
        self.assertEqual(
            set(stack["frontend"]["languages"]),
            {"HTML", "CSS", "JavaScript", "TypeScript"},
        )
        frontend_rules = " ".join(stack["frontend"]["rules"])
        self.assertIn("Do not use QML", frontend_rules)


    def test_root_framework_preserves_the_approved_project_technology(self):
        self.assertNotIn("## 5 Central Testing Engine", self.agent_instructions)
        self.assertIn("QA Automation Engineer", self.engineering_readme)
        self.assertIn("QA Testing Engineer", self.engineering_readme)
        self.assertIn("Intelligent System/AGENT_ROADMAP_AUTOMATION.md", self.agent_instructions)
        self.assertIn("Governance Engine/", self.agent_instructions)
        stack = self.profile["application_stack"]
        self.assertEqual(stack["framework"], "Qt 6")
        self.assertEqual(stack["rendering"], "Qt WebEngine")
        self.assertIn("rendering engine only", stack["rendering_role"])
        frontend_rules = " ".join(stack["frontend"]["rules"])
        self.assertIn("Do not use QML", frontend_rules)
        self.assertIn("Qt Quick", frontend_rules)
        self.assertIn("Qt Widgets", frontend_rules)
        self.assertEqual(stack["application_backend"]["language"], "C++")
        self.assertEqual(stack["ai_layer"]["language"], "Python")
        self.assertEqual(self.profile["development"]["primary_os"], "Windows 11")

    def test_role_map_covers_exactly_14_engineers(self):
        rows = [
            line for line in self.role_map.splitlines()
            if line.startswith("|")
            and len(line.split("|")) > 2
            and line.split("|")[1].strip().isdigit()
        ]
        self.assertEqual(len(rows), 14)

    def test_governance_controller_fails_closed_without_evidence(self):
        import sys

        governance_root = INTELLIGENT_SYSTEM_ROOT / "Governance Engine"
        sys.path.insert(0, str(governance_root))
        from governance_controller import evaluate_completion

        result = evaluate_completion(
            {"selected_engineers": [], "engineer_handoffs": {}, "required_gates": {}, "verifications": {}},
            acceptance_met=False,
            acceptance_evidence="",
            final_summary="",
        )
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("acceptance_criteria_not_met", result["blockers"])

    def test_task_completion_control_is_owned_by_governance(self):
        self.assertTrue((INTELLIGENT_SYSTEM_ROOT / "Governance Engine" / "governance_controller.py").is_file())
        self.assertFalse((ENGINEERS_ROOT / "QA Automation Engineer" / "scripts" / "governance_controller.py").exists())


if __name__ == "__main__":
    unittest.main()
