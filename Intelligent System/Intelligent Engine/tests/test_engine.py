import unittest
from intelligent_engine import IntelligentEngine,TaskRequest,TaskStatus
from intelligent_engine.models import ENGINEER_ROLES,EngineerAssessment,WorkItem
from intelligent_engine.orchestration import validate_assessments,execution_waves
from intelligent_engine.verification import validate_execution_result
class EngineTests(unittest.TestCase):
 def test_fixed_team(self):self.assertEqual(len(ENGINEER_ROLES),25);self.assertEqual(ENGINEER_ROLES[-2:],("QA Automation Engineer","QA Testing Engineer"))
 def test_assessment_order(self):validate_assessments([EngineerAssessment(x,"NO_CHANGE","Not applicable.") for x in ENGINEER_ROLES])
 def test_reject_wrong_order(self):
  with self.assertRaises(ValueError):validate_assessments([EngineerAssessment(x,"NO_CHANGE","No change.") for x in reversed(ENGINEER_ROLES)])
 def test_dependency_order(self):self.assertEqual([[x.item_id for x in w] for w in execution_waves([WorkItem("a","Backend Engineer","A"),WorkItem("b","Frontend Engineer","B",["a"])])],[["a"],["b"]])
 def test_missing_evidence(self):
  with self.assertRaises(ValueError):validate_execution_result({"item_id":"a","status":"PASS"},"a")
 def test_prepare_and_gateway_guard(self):
  req=TaskRequest("test",".");self.assertEqual(IntelligentEngine().prepare(req).status,TaskStatus.PREPARED);self.assertEqual(IntelligentEngine().run(req,None).status,TaskStatus.BLOCKED)
if __name__=="__main__":unittest.main()
