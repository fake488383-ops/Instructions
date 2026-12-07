import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SERVER_DIR = Path(__file__).resolve().parents[1]
FRAMEWORK_ROOT = SERVER_DIR.parent
PROJECT_ROOT = FRAMEWORK_ROOT.parent
sys.path.insert(0, str(SERVER_DIR))
sys.path.insert(0, str(PROJECT_ROOT / "Development Engineers"))
sys.path.insert(0, str(FRAMEWORK_ROOT / "Intelligence Engine"))

import server
from orchestrator import build_orchestration_plan

class DevelopmentEngineerOrchestrationTests(unittest.TestCase):
    def test_all_fourteen_are_assessed_and_qa_roles_are_last_in_order(self):
        names = ["AI-ML Engineer", "Architecture Engineer", "Backend Engineer", "Code Quality Engineer", "Data Engineer", "DevOps Engineer", "Frontend Engineer", "Performance Engineer", "QA Automation Engineer", "QA Testing Engineer", "Release Engineer", "Robotics Engineer", "Security Engineer", "UI-UX Engineer"]
        roles = []
        for name in names:
            roles.append({"name": name, "folder_name": name, "profile": {"task_keywords": ["frontend", "ui"] if name == "Frontend Engineer" else [], "capabilities": ["frontend implementation"] if name == "Frontend Engineer" else []}})
        result = build_orchestration_plan("frontend UI button", roles)
        self.assertEqual(result["assessed_engineer_count"], 14)
        self.assertEqual(result["execution_order"][0], "Architecture Engineer")
        self.assertIn("Frontend Engineer", result["execution_order"])
        self.assertEqual(result["execution_order"][-2:], ["QA Testing Engineer", "QA Automation Engineer"])
        self.assertEqual(result["final_test_report_owner"], "QA Automation Engineer")
        self.assertEqual(result["final_approval_owner"], "Governance Engine")

    def test_ledger_blocks_out_of_order_pass_handoff(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(server, "STATE_DIR", root), patch.object(server, "STATE_FILE", root / "ledger.json"), patch.object(server, "LOCK_FILE", root / "ledger.lock"):
                started = server.start_task("Sequential test", "Verify ordered Engineer handoffs", ["Architecture Engineer", "Backend Engineer", "QA Testing Engineer", "QA Automation Engineer"])
                self.assertEqual(started["status"], "PASS")
                task_id = started["task_id"]
                early = server.record_engineer_handoff(task_id, "Backend Engineer", "PASS", "Backend work complete", "evidence://backend", execution_mode="same_session")
                self.assertEqual(early["status"], "BLOCKED")
                self.assertEqual(early["pending_predecessors"], ["Architecture Engineer"])
                first = server.record_engineer_handoff(task_id, "Architecture Engineer", "PASS", "Architecture reviewed", "evidence://architecture", execution_mode="same_session")
                self.assertEqual(first["status"], "RECORDED")
                second = server.record_engineer_handoff(task_id, "Backend Engineer", "PASS", "Backend work complete", "evidence://backend", execution_mode="same_session")
                self.assertEqual(second["status"], "RECORDED")

if __name__ == "__main__":
    unittest.main()
