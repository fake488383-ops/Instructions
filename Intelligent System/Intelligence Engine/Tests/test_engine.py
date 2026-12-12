import tempfile,unittest
from pathlib import Path
from Core.engine import AutonomousIntelligentEngine
from Coordination.coordinator import ENGINEER_ORDER,DOMAIN_ENGINEERS
class FakeAgent:
    def health(self): return {"healthy":True}
    def assess(self,n,t): return {"status":"RELEVANT" if n=="Backend Engineer" else "NO CHANGE REQUIRED"}
    def execute_domain(self,n,t): return {"status":"PASS","self_test_status":"PASS","self_test_evidence":"unit evidence","evidence":"implementation evidence"}
    def qa_automation(self,t): return {"status":"PASS","evidence":"automated test evidence"}
    def qa_testing(self,t): return {"status":"PASS","evidence":"manual runtime evidence"}
    def recover(self,e): return {"recovered":True}
class EngineTests(unittest.TestCase):
    def test_registry(self):
        self.assertEqual((len(ENGINEER_ORDER),len(DOMAIN_ENGINEERS)),(25,23)); self.assertEqual(ENGINEER_ORDER[-2:],["QA Automation Engineer","QA Testing Engineer"])
    def test_complete_workflow(self):
        with tempfile.TemporaryDirectory() as d:
            e=AutonomousIntelligentEngine(FakeAgent(),Path(d)/"state.db"); t=e.run_task("Test task")
            self.assertEqual(t["status"],"PASS"); self.assertEqual(len(t["assessments"]),25); self.assertIsNotNone(e.get_task(t["task_id"]))
    def test_qa_evidence_gate(self):
        class Bad(FakeAgent):
            def qa_testing(self,t): return {"status":"PASS","evidence":""}
        with tempfile.TemporaryDirectory() as d: self.assertEqual(AutonomousIntelligentEngine(Bad(),Path(d)/"s.db").run_task("Test")["status"],"FAIL")
    def test_offline_blocks(self):
        class Offline(FakeAgent):
            def health(self): return {"healthy":False}
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(RuntimeError): AutonomousIntelligentEngine(Offline(),Path(d)/"s.db").run_task("Test")
if __name__=="__main__": unittest.main()
