import sys
import unittest
from pathlib import Path

SERVER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVER_DIR))
import server


class MCPServerContractTests(unittest.TestCase):
    def test_framework_status_validates_14_roles_and_governance(self):
        result = server.framework_status()
        self.assertEqual(result["engineer_count"], 14)
        self.assertEqual(result["expected_engineer_count"], 14)
        self.assertEqual(result["status"], "PASS")
        self.assertIn("NOT VERIFIED", result["provider_dispatch"])
        self.assertIn("intelligence_planning", result["development_core"])

    def test_development_planning_and_quality_tools_are_available(self):
        plan = server.plan_development("Build API and database backend", requires_build=True)
        self.assertIn(plan["status"], {"READY_FOR_AGENT_REVIEW", "NEEDS_AGENT_REVIEW"})
        self.assertTrue(plan["required_gates"]["tests"])
        contract = server.get_execution_contract(plan)
        self.assertEqual(contract["dispatch_mode"], "ACTIVE_AGENT_COORDINATION")
        quality = server.get_quality_plan(requires_build=True, requires_runtime=True)
        gate_ids = {item["id"] for item in quality["gates"]}
        self.assertTrue({"tests", "manual_qa", "automated_qa", "acceptance", "build", "runtime"} <= gate_ids)

    def test_prepare_development_task_requires_relevant_canonical_owner(self):
        result = server.prepare_development_task(
            "zzzxqv blorf request",
            "zzzxqv blorf quux",
        )
        self.assertEqual(result["status"], "NEEDS_AGENT_REVIEW")
        self.assertNotIn("task", result)

    def test_project_knowledge_tools_persist_and_search_evidence(self):
        result = server.remember_project_knowledge(
            "architecture", "Qt WebEngine renders the frontend", "docs/architecture.md"
        )
        self.assertEqual(result["status"], "PASS")
        found = server.search_project_knowledge("Qt WebEngine frontend")
        self.assertEqual(found["status"], "PASS")
        self.assertGreaterEqual(found["total_matches"], 1)

    def test_list_engineers_reports_canonical_registry(self):
        result = server.list_engineers()
        self.assertEqual(result["count"], 14)
        self.assertEqual(result["expected_count"], 14)
        self.assertEqual(result["status"], "PASS")

    def test_baseline_tests_cannot_be_disabled(self):
        result = server.start_task(
            "Policy test",
            "Verify baseline gate enforcement",
            ["Backend Engineer"],
            requires_tests=False,
        )
        self.assertEqual(result["status"], "FAIL")

    def test_pass_handoff_requires_provider_session_id(self):
        result = server.record_engineer_handoff(
            "missing-task",
            "Backend Engineer",
            "PASS",
            "Work completed",
            "artifact://handoff",
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("session_id", result["reason"])

    def test_resolved_defect_requires_both_qa_retests(self):
        result = server.record_defect(
            "missing-task",
            "D-1",
            "Backend Engineer",
            "HIGH",
            "Regression found",
            status="RESOLVED",
            fix_evidence="artifact://fix",
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("manual retest", result["reason"])


if __name__ == "__main__":
    unittest.main()
