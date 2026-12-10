import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from self_optimization_engine import audit_project


class SelfOptimizationTests(unittest.TestCase):
    def test_detects_invalid_json_and_python_syntax(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "broken.json").write_text("{bad", encoding="utf-8")
            (root / "broken.py").write_text("def broken(:\n", encoding="utf-8")
            result = audit_project(root)
            codes = {item["code"] for item in result["findings"]}
            self.assertIn("INVALID_JSON", codes)
            self.assertIn("PYTHON_SYNTAX_ERROR", codes)
            self.assertEqual(result["mode"], "READ_ONLY")

    def test_ignores_generated_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ignored = root / "node_modules"
            ignored.mkdir()
            (ignored / "broken.py").write_text("def broken(:\n", encoding="utf-8")
            result = audit_project(root)
            self.assertEqual(result["findings_count"], 0)

    def test_flags_large_source_and_todo(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "module.py").write_text("# TODO: profile this\n" + "x = 1\n" * 805, encoding="utf-8")
            result = audit_project(root)
            codes = {item["code"] for item in result["findings"]}
            self.assertIn("OVERSIZED_SOURCE_FILE", codes)
            self.assertIn("MAINTENANCE_DEBT", codes)

    def test_telemetry_must_be_inside_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            external = root.parent / "outside-telemetry.json"
            external.write_text(json.dumps({"cpu_percent": 10}), encoding="utf-8")
            result = audit_project(root, external)
            self.assertIn("TELEMETRY_UNAVAILABLE", {x["code"] for x in result["findings"]})


if __name__ == "__main__":
    unittest.main()
