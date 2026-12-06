import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from Intelligence.planner import build_plan


class DiscoveryAwarePlannerTests(unittest.TestCase):
    def test_discovers_verification_dimensions_from_project_evidence(self):
        result = build_plan({
            "task_id": "task-1",
            "impact_analysis_complete": True,
            "changed_components": ["ui"],
            "discovery_evidence": {
                "status": "DISCOVERED",
                "scope_mode": "CHANGED_FILES",
                "changed_files": ["src/panel.html"],
                "detected_surfaces": ["interactive_ui", "native_ui_bridge"],
                "discovered_test_files": ["tests/test_panel.py"],
            },
            "dependency_map": {},
            "component_test_map": {},
        })
        self.assertIn("manual_user_journey", result["verification_dimensions"])
        self.assertIn("native_bridge_contract", result["verification_dimensions"])
        self.assertEqual(result["candidate_existing_tests"], ["tests/test_panel.py"])
        self.assertEqual(result["regression_scope"], "IMPACTED_ONLY")
        self.assertEqual(result["execution_status"], "NOT EXECUTED")

    def test_unknown_or_full_scan_impact_requires_full_regression(self):
        result = build_plan({
            "task_id": "task-2",
            "impact_analysis_complete": True,
            "discovery_evidence": {
                "status": "DISCOVERED",
                "scope_mode": "FULL_DISCOVERY",
                "changed_files": ["src/main.cpp"],
                "detected_surfaces": ["native_or_build"],
            },
        })
        self.assertEqual(result["regression_scope"], "FULL_SUITE_REQUIRED")
        self.assertIn("full_regression_suite", result["checks"])

    def test_missing_discovery_does_not_claim_known_impact(self):
        result = build_plan({"task_id": "task-3"})
        self.assertEqual(result["regression_scope"], "FULL_SUITE_REQUIRED")
        self.assertEqual(result["discovery_status"], "NOT PROVIDED")

    def test_rejects_missing_task_id(self):
        with self.assertRaises(ValueError):
            build_plan({})


if __name__ == "__main__":
    unittest.main()
