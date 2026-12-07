import json, sys, tempfile, unittest
from pathlib import Path
ENGINEERS_ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ENGINEERS_ROOT))
from capability_registry import validate_registry

class CapabilityRegistryTests(unittest.TestCase):
    def test_valid_registry(self):
        with tempfile.TemporaryDirectory() as tmp:
            role=Path(tmp)/"Example Engineer"; role.mkdir()
            (role/"ENGINEER.md").write_text("# Example Engineer\n",encoding="utf-8")
            data={"schema_version":1,"engineer":"Example Engineer","profile_id":"example","domain_summary":"example",
                  "task_keywords":["example"],"capabilities":["analyze"],"inputs":["task"],"outputs":["report"],
                  "recommended_tools":["python"],"collaborates_with":["QA"],"verification_focus":["correctness"],
                  "operating_rules":["safe"]}
            (role/"CAPABILITY_PROFILE.json").write_text(json.dumps(data),encoding="utf-8")
            result=validate_registry(tmp,1)
            self.assertTrue(result["passed"])
            self.assertEqual(result["valid_profiles"],1)

    def test_missing_profile_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            role=Path(tmp)/"Example Engineer"; role.mkdir()
            (role/"ENGINEER.md").write_text("# Example Engineer\n",encoding="utf-8")
            result=validate_registry(tmp,1)
            self.assertFalse(result["passed"])
            self.assertTrue(any("missing CAPABILITY_PROFILE.json" in e for e in result["errors"]))

if __name__=="__main__":
    unittest.main()
