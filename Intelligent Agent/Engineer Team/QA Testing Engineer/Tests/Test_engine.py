import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from engine import prepare_task
from decision_engine import build_assessment_request
from execution import validate_gateway_result
class ManualQATests(unittest.TestCase):
 def setUp(self): self.task={"task_id":"manual-qa-1","prompt":"Verify current desktop application"}
 def test_gateway_route_and_relative_paths(self):
  r=prepare_task(self.task); self.assertEqual(r["gateway_route"],"Intelligent Engine -> Agent Gateway -> Kilo Code")
  self.assertFalse(Path(r["engineer_root"]).is_absolute())
 def test_manual_plan_checks_fresh_artifact_and_workflows(self):
  p=build_assessment_request(self.task,"QA Testing Engineer","manual QA")
  self.assertEqual(p["qa_kind"],"MANUAL_FINAL_QA"); self.assertTrue(any("stale" in x.lower() for x in p["plan"]))
 def test_manual_pass_requires_manual_evidence(self):
  r={"status":"PASS","summary":"ok","final_qa":{"kind":"MANUAL_FINAL_QA","outcome":"PASS","checks":["launch","workflow"],"evidence":["tests/artifacts/ui-notes.txt"]}}
  self.assertEqual(validate_gateway_result(r,"MANUAL_FINAL_QA")["status"],"PASS")
 def test_automation_only_result_cannot_pass_manual_qa(self):
  r={"status":"PASS","summary":"wrong","final_qa":{"kind":"AUTOMATED_FINAL_QA","outcome":"PASS","checks":["pytest"],"evidence":["junit.xml"]}}
  with self.assertRaises(ValueError): validate_gateway_result(r,"MANUAL_FINAL_QA")
if __name__=="__main__": unittest.main()
