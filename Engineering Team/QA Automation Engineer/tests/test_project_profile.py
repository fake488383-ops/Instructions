"""Regression checks for the canonical Agentic AI project constraints."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ENGINEERS_ROOT = Path(__file__).resolve().parents[2]
REPOSITORY_ROOT = ENGINEERS_ROOT.parent


class ProjectProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profile = json.loads(
            (ENGINEERS_ROOT / "PROJECT_PROFILE.json").read_text(encoding="utf-8")
        )
        cls.agent_instructions = (REPOSITORY_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        cls.role_map = (ENGINEERS_ROOT / "AGENTIC_AI_ENGINEERING_MAP.md").read_text(encoding="utf-8")
        cls.engineering_readme = (ENGINEERS_ROOT / "README.md").read_text(encoding="utf-8")
        cls.engineering_governance = (ENGINEERS_ROOT / "ENGINEERING_GOVERNANCE.md").read_text(encoding="utf-8")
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


    def test_engineering_framework_preserves_the_approved_project_technology(self):
        self.assertNotIn("## 5 Central Testing Engine", self.engineering_governance)
        self.assertIn("QA Automation Engineer", self.engineering_readme)
        self.assertIn("QA Testing Engineer", self.engineering_readme)
        self.assertIn("Application framework: Qt 6", self.engineering_governance)
        self.assertIn("Qt WebEngine for rendering", self.engineering_governance)
        self.assertIn("Application backend: C++", self.engineering_governance)
        self.assertIn("AI/agent intelligence and framework automation: Python", self.engineering_governance)
        self.assertIn("QML, Qt Quick and Qt Widgets are not part", self.engineering_governance)
        self.assertIn("entry point", self.agent_instructions)
        stack = self.profile["application_stack"]
        self.assertEqual(stack["framework"], "Qt 6")
        self.assertEqual(stack["rendering"], "Qt WebEngine")
        self.assertIn("rendering engine only", stack["rendering_role"])
        self.assertEqual(stack["application_backend"]["language"], "C++")
        self.assertEqual(stack["ai_layer"]["language"], "Python")
        self.assertEqual(self.profile["development"]["primary_os"], "Windows 11")

    def test_role_map_covers_exactly_35_engineers(self):
        rows = [
            line for line in self.role_map.splitlines()
            if line.startswith("|")
            and len(line.split("|")) > 2
            and line.split("|")[1].strip().isdigit()
        ]
        self.assertEqual(len(rows), 35)

    def test_task_planner_does_not_assume_unverified_project_profile(self):
        import sys

        scripts = ENGINEERS_ROOT / "QA Automation Engineer" / "scripts"
        sys.path.insert(0, str(ENGINEERS_ROOT))
        sys.path.insert(0, str(scripts))
        import task_orchestrator

        plan = task_orchestrator.build_task_plan("Review a frontend UI change")
        self.assertFalse(plan["project_context"]["profile_used"])
        self.assertTrue(plan["project_context"]["profile_status"].startswith("IGNORED"))


if __name__ == "__main__":
    unittest.main()
