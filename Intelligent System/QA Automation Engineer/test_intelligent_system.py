import tempfile
import unittest
import sys
from pathlib import Path
CORE_ROOT = Path(__file__).resolve().parents[1] / "Core"
if str(CORE_ROOT) not in sys.path:
    sys.path.insert(0, str(CORE_ROOT))
import intelligent_system as core

class IntelligentSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        core.DATA_DIR=Path(self.temp.name); core.TASKS_DIR=core.DATA_DIR/"tasks"
    def tearDown(self): self.temp.cleanup()
    def test_task_lifecycle_and_feedback(self):
        task=core.create_task("Voice button","Add a voice assistant button with microphone input")
        self.assertEqual(task["state"],"PLANNED")
        ids={x["role_id"] for x in task["specialist_plan"]["roles"]}
        self.assertTrue({"ui_frontend","audio_voice"}.issubset(ids))
        core.record_result(task["task_id"],"QA Engineer","Microphone permission","FAIL","Prompt absent",expected="Prompt",actual="Absent")
        self.assertEqual(core.get_feedback(task["task_id"])[0]["to"],"AI Agent")
        core.record_result(task["task_id"],"QA Engineer","Microphone permission","PASS","Prompt appeared",evidence=["manual-verification-log"])
        for criterion in task["acceptance_criteria"]:
            core.record_acceptance_criterion(task["task_id"],criterion,"PASS","Verified with evidence",["test-evidence"])
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"],"PASS")
        self.assertEqual(core.get_feedback(task["task_id"]),[])
    def test_one_passing_check_does_not_complete_unverified_criteria(self):
        task=core.create_task("Task","Fix an API endpoint",["API returns expected response","Regression suite passes"])
        core.record_result(task["task_id"],"QA Automation Engineer","API smoke","PASS","Response is correct",evidence=["api-smoke-log"])
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"],"NOT VERIFIED")
        core.record_acceptance_criterion(task["task_id"],"API returns expected response","PASS","Verified",["api-log"])
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"],"NOT VERIFIED")
        core.record_acceptance_criterion(task["task_id"],"Regression suite passes","PASS","Verified",["test-log"])
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"],"PASS")
    def test_pass_without_evidence_does_not_complete_task(self):
        task=core.create_task("Task","Update a service",["Service behaves correctly"])
        core.record_result(task["task_id"],"QA Automation Engineer","Service test","PASS","It passed")
        core.record_acceptance_criterion(task["task_id"],"Service behaves correctly","PASS","Confirmed",["acceptance-log"])
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"],"NOT VERIFIED")

    def test_dependency_order_must_be_topological(self):
        plan={"roles":[
            {"role_id":"frontend","title":"Frontend","rationale":"UI","responsibilities":["Build UI"],"depends_on":["backend"]},
            {"role_id":"backend","title":"Backend","rationale":"API","responsibilities":["Build API"],"depends_on":[]}],
            "execution_order":["frontend","backend"]}
        with self.assertRaises(ValueError):
            core.validate_specialist_plan(plan)

    def test_dependency_cycle_rejected(self):
        plan={"roles":[
            {"role_id":"a","title":"A","rationale":"A","responsibilities":["A"],"depends_on":["b"]},
            {"role_id":"b","title":"B","rationale":"B","responsibilities":["B"],"depends_on":["a"]}],
            "execution_order":["a","b"]}
        with self.assertRaises(ValueError):
            core.validate_specialist_plan(plan)

    def test_unknown_acceptance_criterion_rejected(self):
        task=core.create_task("Task","Update backend")
        with self.assertRaises(ValueError):
            core.record_acceptance_criterion(task["task_id"],"Not declared","PASS","Done")
    def test_unrun_checks_are_not_verified(self):
        task=core.create_task("Small change","Update a label")
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"],"NOT VERIFIED")
    def test_invalid_status_rejected(self):
        task=core.create_task("Task","Request")
        with self.assertRaises(ValueError): core.record_result(task["task_id"],"QA Engineer","test","MAYBE","unknown")
    def test_health_reports_writable_store(self):
        self.assertEqual(core.health()["checks"]["task_store_writable"]["status"],"PASS")
    def test_single_domain_selection(self):
        result=core.suggest_specialist_roles("Improve CSS layout and button alignment")
        self.assertEqual({x["role_id"] for x in result["roles"]},{"ui_frontend"})
    def test_multi_domain_lead_is_task_scoped(self):
        result=core.suggest_specialist_roles("Fix microphone speech transcription and build the Windows EXE")
        ids={x["role_id"] for x in result["roles"]}
        self.assertTrue({"audio_voice","build_release","architecture"}.issubset(ids))
        self.assertEqual(result["lead_scope"],"This task only")
        self.assertEqual(result["parallel_execution"],"NOT_ASSUMED")
    def test_unmatched_request_does_not_invent_role(self):
        result=core.suggest_specialist_roles("Please help me with an unspecified issue")
        self.assertEqual(result["roles"],[])
        self.assertEqual(result["status"],"NEEDS_HOST_ANALYSIS")
    def test_host_plan_validated_and_saved(self):
        task=core.create_task("Feature","Implement a custom feature")
        plan={"roles":[{"role_id":"custom","title":"Custom Domain","rationale":"Project inspection found it is affected.","responsibilities":["Inspect and implement subsystem."],"depends_on":[]}],"execution_order":["custom"],"lead_role":"custom"}
        self.assertEqual(core.submit_specialist_plan(task["task_id"],plan)["analysis_method"],"host_ai_agent")
        self.assertEqual(core.get_task(task["task_id"])["specialist_plan"]["lead_scope"],"This task only")
    def test_unknown_dependency_rejected(self):
        with self.assertRaises(ValueError):
            core.validate_specialist_plan({"roles":[{"role_id":"a","title":"A","rationale":"Why","responsibilities":["Work"],"depends_on":["missing"]}],"execution_order":["a"]})
    def test_latest_failure_overrides_old_pass(self):
        task=core.create_task("Task","Fix an API endpoint")
        core.record_result(task["task_id"],"QA Automation Engineer","API test","PASS","Passed",evidence=["api-test-log"])
        core.record_result(task["task_id"],"QA Automation Engineer","API test","FAIL","Regression")
        self.assertEqual(core.evaluate_task(task["task_id"])["completion"],"FAIL")

if __name__=="__main__": unittest.main()
