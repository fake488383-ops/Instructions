import unittest
from engine import IntelligentEngine
from models import ENGINEER_ROLES,EngineerAssessment,TaskRequest,TaskStatus,WorkItem
from coordination import collect_assessments,execution_waves
from verification import validate_execution_result
class Gateway:
 def assess(self,role,task):return EngineerAssessment(role,"NO_CHANGE","No change required.")
 def execute(self,item,task):return {"item_id":item.item_id,"status":"PASS","evidence":["test-fixture"]}
 def run_qa(self,role,task,execution):return {"status":"PASS","evidence":["qa-fixture"]}
class EngineTests(unittest.TestCase):
 def test_fixed_25(self):self.assertEqual(len(ENGINEER_ROLES),25);self.assertEqual(ENGINEER_ROLES[-2:],("QA Automation Engineer","QA Testing Engineer"))
 def test_all_assessments(self):self.assertEqual(len(collect_assessments(Gateway(),TaskRequest("test","."))),25)
 def test_dependency_waves(self):self.assertEqual([[x.item_id for x in w] for w in execution_waves([WorkItem("a","Backend Engineer","A"),WorkItem("b","Frontend Engineer","B",["a"])])],[["a"],["b"]])
 def test_evidence_gate(self):
  with self.assertRaises(ValueError):validate_execution_result({"item_id":"x","status":"PASS"},"x")
 def test_no_gateway_blocked(self):self.assertEqual(IntelligentEngine().run(TaskRequest("test","."),None).status,TaskStatus.BLOCKED)
 def test_no_change_flow_and_qa_order(self):
  result=IntelligentEngine().run(TaskRequest("test","."),Gateway());self.assertEqual(result.status,TaskStatus.PASS);self.assertEqual([x["role"] for x in result.qa],["QA Automation Engineer","QA Testing Engineer"])
if __name__=="__main__":unittest.main()
