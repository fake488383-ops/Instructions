import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from engine import prepare_task
from decision_engine import build_assessment_request
from execution import validate_gateway_result

class AutomationQATests(unittest.TestCase):
 def setUp(self): self.task={"task_id":"auto-qa-1","prompt":"Test changed checkout workflow"}
 def test_existing_gateway_route_and_relative_paths(self):
  r=prepare_task(self.task); self.assertEqual(r["gateway_route"],"Intelligent Engine -> Agent Gateway -> Kilo Code")
  self.assertEqual(r["project_root"],"."); self.assertFalse(Path(r["engineer_root"]).is_absolute())
 def test_automated_scope_is_specific(self):
  p=build_assessment_request(self.task,"QA Automation Engineer","automated QA")
  self.assertEqual(p["qa_kind"],"AUTOMATED_FINAL_QA"); self.assertTrue(any("regression" in x.lower() for x in p["plan"]))
 def test_pass_requires_automated_evidence(self):
  r={"status":"PASS","summary":"ok","final_qa":{"kind":"AUTOMATED_FINAL_QA","outcome":"PASS","checks":["pytest"],"evidence":["tests/artifacts/junit.xml"]}}
  self.assertEqual(validate_gateway_result(r,"AUTOMATED_FINAL_QA")["status"],"PASS")
 def test_wrong_qa_kind_rejected(self):
  r={"status":"PASS","summary":"wrong","final_qa":{"kind":"MANUAL_FINAL_QA","outcome":"PASS","checks":["GUI"],"evidence":["ui.txt"]}}
  with self.assertRaises(ValueError): validate_gateway_result(r,"AUTOMATED_FINAL_QA")
if __name__=="__main__": unittest.main()
