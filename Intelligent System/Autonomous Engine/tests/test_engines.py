"""Standard-library regression tests for Intelligent System capability engines."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evidence_verifier import verify
from project_impact_analyzer import analyze
from self_improvement_engine import analyze as analyze_history
from health_monitor import check

class EngineTests(unittest.TestCase):
    def test_evidence_manifest_verifies_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); evidence=root/"evidence"; evidence.mkdir()
            artifact=evidence/"result.txt"; artifact.write_text("verified",encoding="utf-8")
            manifest=root/"manifest.json"
            manifest.write_text(json.dumps({"schema_version":1,"task_id":"t1",
                "commands":[{"command":"test command","exit_code":0}],
                "artifacts":[{"path":"result.txt","sha256":hashlib.sha256(b"verified").hexdigest()}]}),encoding="utf-8")
            self.assertEqual(verify(manifest,evidence)["status"],"PASS")

    def test_evidence_rejects_path_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); evidence=root/"evidence"; evidence.mkdir()
            outside=root/"outside.txt"; outside.write_text("x",encoding="utf-8")
            manifest=root/"manifest.json"
            manifest.write_text(json.dumps({"schema_version":1,"commands":[{"exit_code":0}],
                "artifacts":[{"path":"../outside.txt","sha256":hashlib.sha256(b"x").hexdigest()}]}),encoding="utf-8")
            self.assertEqual(verify(manifest,evidence)["status"],"FAIL")

    def test_impact_analyzer_uses_full_regression_when_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"src").mkdir(); (root/"src"/"new_module.py").write_text("x=1",encoding="utf-8")
            result=analyze(root,["src/new_module.py"])
            self.assertIn("full_regression",result["recommended_tests"])

    def test_self_improvement_waits_for_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=analyze_history(Path(tmp)/"missing.jsonl")
            self.assertEqual(result["status"],"NOT_VERIFIED")

    def test_health_monitor_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); tools=root/"Tools"; tools.mkdir()
            result=check(root/"state.json",[tools],root/"evidence")
            self.assertIn(result["status"],{"PASS","NOT_VERIFIED"})

if __name__=="__main__":
    unittest.main()
