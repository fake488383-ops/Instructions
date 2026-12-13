import tempfile
import unittest
from pathlib import Path

from Core.engine import AutonomousIntelligentEngine
from Core.state import StateStore
from Coordination.coordinator import ENGINEER_ORDER, DOMAIN_ENGINEERS


class FakeAgent:
    def health(self):
        return {"healthy": True}

    def mcp_health(self):
        return {"healthy": True, "tool_invocation": "PASS"}

    def assess(self, name, task):
        return {
            "status": "RELEVANT" if name == "Backend Engineer" else "NO CHANGE REQUIRED",
            "evidence": f"Live assessment response from {name}.",
        }

    def execute_domain(self, name, task):
        return {
            "status": "PASS",
            "self_test_status": "PASS",
            "self_test_evidence": "unit evidence",
            "evidence": "implementation evidence",
        }

    def qa_automation(self, task):
        return {"status": "PASS", "evidence": "automated test evidence"}

    def qa_testing(self, task):
        return {"status": "PASS", "evidence": "manual runtime evidence"}

    def recover(self, failure):
        return {"recovered": True}

    def readiness_audit(self):
        checks = {
            name: {"status": "PASS", "evidence": f"verified {name}"}
            for name in (
                "mcp_server_connection", "mcp_tool_discovery", "mcp_tool_invocation",
                "agent_health", "engineer_registry", "qa_automation_tools",
                "qa_testing_tools", "project_structure", "project_read",
                "project_write", "terminal_process_execution",
            )
        }
        checks["engineer_activation"] = {
            "status": "PASS",
            "evidence": "All 25 Engineers returned live activation responses.",
            "engineers": [
                {"name": name, "status": "PASS", "evidence": f"response from {name}"}
                for name in ENGINEER_ORDER
            ],
        }
        return {
            "checks": checks,
            "gui_application_applicable": False,
            "build_launch_applicable": False,
        }

    def repair_readiness(self, issue):
        return {"status": "PASS", "evidence": "Readiness repair completed."}


class EngineTests(unittest.TestCase):
    def test_registry(self):
        self.assertEqual((len(ENGINEER_ORDER), len(DOMAIN_ENGINEERS)), (25, 23))
        self.assertEqual(
            ENGINEER_ORDER[-2:],
            ["QA Automation Engineer", "QA Testing Engineer"],
        )

    def test_complete_workflow(self):
        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(
                FakeAgent(), Path(directory) / "state.db"
            )
            self.assertEqual(engine.run_readiness()["status"], "READY")
            task = engine.run_task("Test task")
            self.assertEqual(task["status"], "PASS")
            self.assertEqual(len(task["assessments"]), 25)
            self.assertIsNotNone(engine.get_task(task["task_id"]))

    def test_qa_evidence_gate(self):
        class Bad(FakeAgent):
            def qa_testing(self, task):
                return {"status": "PASS", "evidence": ""}

        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(
                Bad(), Path(directory) / "state.db"
            )
            engine.run_readiness()
            self.assertEqual(engine.run_task("Test")["status"], "FAIL")

    def test_offline_blocks(self):
        class Offline(FakeAgent):
            def health(self):
                return {"healthy": False}

        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(
                Offline(), Path(directory) / "state.db"
            )
            with self.assertRaises(RuntimeError):
                engine.run_task("Test")

    def test_readiness_requires_live_audit_and_all_25_engineers(self):
        class ReadinessAgent(FakeAgent):
            def readiness_audit(self):
                checks = {
                    name: {"status": "PASS", "evidence": f"verified {name}"}
                    for name in (
                        "mcp_server_connection", "mcp_tool_discovery",
                        "mcp_tool_invocation", "agent_health", "engineer_registry",
                        "qa_automation_tools", "qa_testing_tools", "project_structure",
                        "project_read", "project_write", "terminal_process_execution",
                    )
                }
                checks["engineer_activation"] = {
                    "status": "PASS",
                    "evidence": "All registered Engineers responded to live activation probes.",
                    "engineers": [
                        {"name": name, "status": "PASS", "evidence": f"live response from {name}"}
                        for name in ENGINEER_ORDER
                    ],
                }
                return {"checks": checks, "gui_application_applicable": False, "build_launch_applicable": False}

        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(ReadinessAgent(), Path(directory) / "state.db")
            result = engine.run_readiness()
            self.assertEqual(result["status"], "READY")
            self.assertFalse(result["product_development_started"])

    def test_readiness_repair_rechecks_until_pass(self):
        class RepairingAgent(FakeAgent):
            def __init__(self):
                self.audits = 0

            def readiness_audit(self):
                self.audits += 1
                checks = {
                    name: {"status": "PASS", "evidence": f"verified {name}"}
                    for name in (
                        "mcp_server_connection", "mcp_tool_discovery",
                        "mcp_tool_invocation", "agent_health", "engineer_registry",
                        "qa_automation_tools", "qa_testing_tools", "project_structure",
                        "project_read", "project_write", "terminal_process_execution",
                    )
                }
                checks["engineer_activation"] = {
                    "status": "PASS", "evidence": "activation verified",
                    "engineers": [
                        {"name": name, "status": "PASS", "evidence": "live response"}
                        for name in ENGINEER_ORDER
                    ],
                }
                if self.audits == 1:
                    checks["mcp_tool_discovery"] = {"status": "FAIL", "evidence": ""}
                return {"checks": checks, "gui_application_applicable": False, "build_launch_applicable": False}

            def repair_readiness(self, issue):
                return {"status": "PASS", "evidence": "Host Agent repaired MCP discovery configuration."}

        with tempfile.TemporaryDirectory() as directory:
            agent = RepairingAgent()
            engine = AutonomousIntelligentEngine(agent, Path(directory) / "state.db")
            result = engine.run_readiness()
            self.assertEqual(result["status"], "READY")
            self.assertEqual(agent.audits, 2)

    def test_qa_failure_is_corrected_and_retested(self):
        class CorrectingAgent(FakeAgent):
            def __init__(self):
                self.automation_runs = 0

            def qa_automation(self, task):
                self.automation_runs += 1
                if self.automation_runs == 1:
                    return {
                        "status": "FAIL",
                        "evidence": "Regression test failed.",
                        "failed_checks": [{"owner": "Backend Engineer", "check": "backend regression", "evidence": "test failure"}],
                    }
                return {"status": "PASS", "evidence": "Regression suite passed after correction."}

            def assign_correction(self, issue, task):
                return {
                    "status": "PASS", "evidence": "Backend regression corrected and unit-tested.",
                    "self_test_status": "PASS", "self_test_evidence": "Backend correction unit test passed.",
                }

        with tempfile.TemporaryDirectory() as directory:
            agent = CorrectingAgent()
            engine = AutonomousIntelligentEngine(agent, Path(directory) / "state.db")
            self.assertEqual(engine.run_readiness()["status"], "READY")
            task = engine.run_task("Test correction lifecycle")
            self.assertEqual(task["status"], "PASS")
            self.assertEqual(agent.automation_runs, 2)
            self.assertEqual(len(task["corrections"]), 1)

    def test_readiness_without_adapter_is_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            class NoAuditAgent(FakeAgent):
                readiness_audit = None

            engine = AutonomousIntelligentEngine(NoAuditAgent(), Path(directory) / "state.db")
            result = engine.run_readiness()
            self.assertEqual(result["status"], "BLOCKED")

    def test_database_file_can_be_removed_after_use(self):
        with tempfile.TemporaryDirectory() as directory:
            database_path = Path(directory) / "state.db"
            store = StateStore(database_path)
            store.save(
                {
                    "task_id": "cleanup-check",
                    "updated_at": "2026-01-01T00:00:00+00:00",
                    "status": "PASS",
                }
            )
            self.assertEqual(store.get("cleanup-check")["status"], "PASS")
            database_path.unlink()
            self.assertFalse(database_path.exists())


if __name__ == "__main__":
    unittest.main()
