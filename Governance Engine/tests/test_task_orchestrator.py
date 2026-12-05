import sys
import tempfile
from pathlib import Path
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "Intelligence"))
sys.path.insert(0, str(HERE.parents[2] / "Engineering Team"))
import unittest
from task_orchestrator import build_task_plan, discover_engineers
from role_index import build_role_index
from project_index import build_project_index


class TaskOrchestratorTests(unittest.TestCase):
    def test_discovers_35_charters_without_loading_every_charter(self):
        engineers = discover_engineers()
        self.assertEqual(len(engineers), 35)
        self.assertTrue(all(Path(item["charter"]).is_file() for item in engineers))
        self.assertTrue(all(Path(item["capability_profile"]).is_file() for item in engineers))
        self.assertNotIn("content", engineers[0])

    def test_plan_has_five_phases_and_separate_qa_roles(self):
        plan = build_task_plan("Fix frontend CSS layout and test responsive behavior")
        self.assertEqual(len(plan["workflow"]), 5)
        self.assertEqual(plan["engineer_count_discovered"], 35)
        self.assertTrue(plan["all_roles_assessed_via_registry"])
        selection = plan["governance_role_selection"]
        self.assertEqual(selection["authority"], "GOVERNANCE_ENGINE")
        self.assertEqual(selection["mode"], "EVALUATE_ALL_PROFILES_ACTIVATE_RELEVANT_ONLY")
        self.assertEqual(selection["profiles_evaluated"], 35)
        self.assertEqual(selection["expected_profiles"], 35)
        self.assertGreaterEqual(len(selection["selected_engineers"]), 1)
        self.assertEqual(
            len({item["engineer"] for item in selection["selected_engineers"]}),
            len(selection["selected_engineers"]),
        )
        self.assertTrue(all(
            item["activation"] == "REQUIRED_REAL_PROVIDER_DISPATCH"
            for item in selection["selected_engineers"]
        ))
        self.assertTrue(plan["all_role_profiles_available"])
        self.assertIn("Frontend Engineer", plan["selected_engineers"])
        self.assertIn("QA Testing Engineer", plan["selected_engineers"])
        self.assertIn("QA Automation Engineer", plan["selected_engineers"])
        self.assertTrue(plan["safety"]["no_file_mutations"])
        self.assertFalse(plan["execution_boundary"]["live_execution_claimed"])
        self.assertEqual(plan["execution_policy"]["default_mode"], "SERIAL")
        self.assertEqual(plan["execution_policy"]["qa_sequence"], ["QA Testing Engineer", "QA Automation Engineer"])

    def test_missing_project_profile_is_not_a_planning_blocker(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = build_task_plan("Review a documentation change", project_root=tmp)
            self.assertEqual(plan["project_context"]["profile_status"], "NOT PRESENT")
            self.assertFalse(plan["project_context"]["profile_used"])
            self.assertFalse(plan["project_context"]["technology_detection_required"], repr(plan["project_context"]))
            self.assertTrue(plan["project_context"]["technology_detection_performed"], repr(plan["project_context"]))
            self.assertIsNotNone(plan["project_context"]["technology_detection"], repr(plan["project_context"]))

    def test_unverified_profile_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            profile_dir = Path(tmp) / "Engineering Team"
            profile_dir.mkdir()
            (profile_dir / "PROJECT_PROFILE.json").write_text(
                '{"project":{"name":"Unrelated","root_markers":["missing.marker"]}}',
                encoding="utf-8",
            )
            plan = build_task_plan("Review a frontend change", project_root=tmp)
            self.assertFalse(plan["project_context"]["profile_used"])
            self.assertTrue(plan["project_context"]["profile_status"].startswith("IGNORED"))

    def test_role_index_cache_reuses_unchanged_profiles(self):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / "role-index.json"
            first = build_role_index(HERE.parents[2] / "Engineering Team", cache_path=cache)
            second = build_role_index(HERE.parents[2] / "Engineering Team", cache_path=cache)
            self.assertEqual(first["cache_status"], "REBUILT")
            self.assertEqual(second["cache_status"], "HIT")
            self.assertEqual(second["engineer_count"], 35)

    def test_role_index_refreshes_only_changed_engineer_entry(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / "role-index.json"
            first = build_role_index(HERE.parents[2] / "Engineering Team", cache_path=cache)
            payload = json.loads(cache.read_text(encoding="utf-8"))
            payload["fingerprints"]["Backend Engineer"]["ENGINEER.md"] = "changed-fingerprint"
            cache.write_text(json.dumps(payload), encoding="utf-8")
            refreshed = build_role_index(HERE.parents[2] / "Engineering Team", cache_path=cache)
            self.assertEqual(first["cache_status"], "REBUILT")
            self.assertEqual(refreshed["cache_status"], "PARTIAL_REFRESH")
            self.assertEqual(refreshed["refreshed_roles"], ["Backend Engineer"])

    def test_documentation_only_task_does_not_force_product_qa(self):
        plan = build_task_plan("Documentation-only README update")
        self.assertTrue(plan["documentation_only"])
        self.assertNotIn("QA Testing Engineer", plan["selected_engineers"])
        self.assertNotIn("QA Automation Engineer", plan["selected_engineers"])
        self.assertEqual(plan["mandatory_roles"], {})
        self.assertEqual(plan["execution_policy"]["qa_sequence"], [])
        mixed = build_task_plan("Update docs and refactor backend code")
        self.assertFalse(mixed["documentation_only"])
        self.assertIn("QA Testing Engineer", mixed["selected_engineers"])

    def test_project_index_caches_and_refreshes_changed_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            root.mkdir()
            (root / "README.md").write_text("initial", encoding="utf-8")
            cache = root / "Governance Engine" / "Data" / ".cache" / "project_index.json"
            first = build_project_index(root, cache_path=cache)
            second = build_project_index(root, cache_path=cache)
            self.assertEqual(first["cache_status"], "REBUILT")
            self.assertEqual(second["cache_status"], "HIT")
            (root / "main.py").write_text("print('hello')", encoding="utf-8")
            third = build_project_index(root, cache_path=cache)
            self.assertEqual(third["cache_status"], "PARTIAL_REFRESH")
            self.assertIn("main.py", third["changes"]["added"])
            self.assertTrue(third["technology_detection"]["safety"]["read_only"])

    def test_empty_task_is_rejected(self):
        with self.assertRaises(ValueError):
            build_task_plan("  ")


if __name__ == "__main__":
    unittest.main()
