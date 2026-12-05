import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from qa_scope_discovery import discover_test_scope


class TestDiscoveryTests(unittest.TestCase):
    def test_discovers_project_surfaces_and_existing_tests(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "ui").mkdir()
            (root / "tests").mkdir()
            (root / "ui" / "panel.html").write_text('<button id="talk">Talk</button>', encoding="utf-8")
            (root / "ui" / "bridge.cpp").write_text("QWebChannel channel; connect(a, b);", encoding="utf-8")
            (root / "tests" / "test_panel.py").write_text("def test_panel(): pass", encoding="utf-8")
            result = discover_test_scope(root, task_description="Update assistant interaction")
            self.assertIn("interactive_ui", result["detected_surfaces"])
            self.assertIn("native_ui_bridge", result["detected_surfaces"])
            self.assertEqual(result["test_inventory_count"], 1)
            self.assertTrue(any(item["evidence_type"] == "html_controls" for item in result["feature_evidence"]))

    def test_changed_file_scope_is_respected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "a.py").write_text("print('a')", encoding="utf-8")
            (root / "b.html").write_text("<button>Other</button>", encoding="utf-8")
            result = discover_test_scope(root, changed_files=["a.py"])
            self.assertEqual(result["scope_mode"], "CHANGED_FILES")
            self.assertEqual(result["changed_files"], ["a.py"])
            self.assertNotIn("interactive_ui", result["detected_surfaces"])

    def test_missing_root_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            missing = Path(temp) / "missing"
            with self.assertRaises(ValueError):
                discover_test_scope(missing)

    def test_discovery_never_claims_tests_ran(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = discover_test_scope(root)
            self.assertNotIn("tests_passed", result)
            self.assertIn("not a test plan", result["planning_rule"].lower())


if __name__ == "__main__":
    unittest.main()
