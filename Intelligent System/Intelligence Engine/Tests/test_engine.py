import tempfile
import unittest
from pathlib import Path

from Core.engine import AutonomousIntelligentEngine
from Core.state import StateStore
from Coordination.coordinator import DOMAIN_ENGINEERS, QA_ENGINEERS
from Monitoring.monitor import Monitor
from Recovery.recovery import Recovery


def domain_assessments(work_required=False):
    rows = []
    for name in DOMAIN_ENGINEERS:
        required = work_required and name == "Backend Engineer"
        rows.append({
            "engineer": name,
            "status": "WORK REQUIRED" if required else "NO CHANGE REQUIRED",
            "rationale": "Implement the scoped backend change." if required else "No domain change is needed.",
            "evidence": f"Live assessment evidence from {name}.",
            **({
                "package_id": "backend-package",
                "scope": "Implement the requested backend behavior.",
                "acceptance_criteria": ["Backend behavior passes its unit checks."],
                "resources": ["Backend/src/service.py"],
            } if required else {}),
        })
    return rows


class EngineRuntimeTests(unittest.TestCase):
    def test_direct_mcp_workflow_completes_without_adapter(self):
        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(Path(directory) / "engine.db", max_parallel=3)
            task = engine.create_task("Implement backend behavior")
            task = engine.record_assessments(task["task_id"], domain_assessments(work_required=True))
            batch = engine.next_batch(task["task_id"])
            self.assertEqual(batch["dispatch_mode"], "SINGLE")
            self.assertEqual(batch["ready_packages"][0]["package_id"], "backend-package")
            engine.record_execution(task["task_id"], "backend-package", {
                "status": "PASS",
                "evidence": "Backend implementation completed by Kilo Code.",
                "self_test_status": "PASS",
                "self_test_evidence": "Backend unit tests passed.",
            })
            engine.record_qa(task["task_id"], QA_ENGINEERS[0], {
                "status": "PASS", "evidence": "Automated QA passed."
            })
            engine.record_qa(task["task_id"], QA_ENGINEERS[1], {
                "status": "PASS", "evidence": "Manual QA passed."
            })
            final = engine.finalize(task["task_id"])
            self.assertEqual(final["status"], "PASS")
            self.assertIsNotNone(engine.get_task(task["task_id"]))

    def test_requires_all_23_domain_assessments(self):
        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(Path(directory) / "engine.db")
            task = engine.create_task("Test")
            with self.assertRaisesRegex(ValueError, "Missing mandatory"):
                engine.record_assessments(task["task_id"], domain_assessments()[:-1])

    def test_qa_cannot_start_before_domain_integration(self):
        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(Path(directory) / "engine.db")
            task = engine.create_task("Test")
            engine.record_assessments(task["task_id"], domain_assessments(work_required=True))
            with self.assertRaisesRegex(ValueError, "all domain work packages"):
                engine.record_qa(task["task_id"], QA_ENGINEERS[0], {
                    "status": "PASS", "evidence": "Should not be accepted."
                })

    def test_qa_order_is_enforced(self):
        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(Path(directory) / "engine.db")
            task = engine.create_task("Test")
            engine.record_assessments(task["task_id"], domain_assessments())
            with self.assertRaisesRegex(ValueError, "only after QA Automation"):
                engine.record_qa(task["task_id"], QA_ENGINEERS[1], {
                    "status": "PASS", "evidence": "Manual QA evidence."
                })

    def test_genuine_blocked_assessment_does_not_invent_access(self):
        with tempfile.TemporaryDirectory() as directory:
            engine = AutonomousIntelligentEngine(Path(directory) / "engine.db")
            task = engine.create_task("Test")
            rows = domain_assessments()
            rows[0]["status"] = "BLOCKED"
            rows[0]["rationale"] = "A required host permission is not present."
            engine.record_assessments(task["task_id"], rows)
            self.assertEqual(engine.finalize(task["task_id"])["status"], "BLOCKED")

    def test_monitor_validates_fresh_host_evidence_without_probing_host(self):
        checks = {
            name: {"status": "PASS", "evidence": f"Evidence for {name}"}
            for name in (
                "mcp_server_connection", "mcp_tool_discovery", "mcp_tool_invocation",
                "agent_health", "engineer_registry", "engineer_activation",
                "qa_automation_tools", "qa_testing_tools", "project_structure",
                "project_read", "project_write", "terminal_process_execution",
            )
        }
        checks["engineer_activation"]["engineers"] = [
            {"name": name, "status": "PASS", "evidence": f"Activation evidence for {name}"}
            for name in DOMAIN_ENGINEERS + QA_ENGINEERS
        ]
        result = Monitor().readiness({"checks": checks})
        self.assertEqual(result["status"], "PASS")

    def test_recovery_only_plans_and_requires_fresh_verification(self):
        recovery = Recovery(max_attempts=2)
        plan = recovery.plan({"failure": "MCP tool discovery failed"}, 1)
        self.assertEqual(plan["status"], "REPAIR_PLAN_READY")
        self.assertTrue(plan["host_execution_required"])
        self.assertEqual(
            recovery.verify(
                {"status": "PASS", "evidence": "Kilo Code repaired MCP configuration."},
                {"healthy": True},
            )["status"],
            "PASS",
        )


if __name__ == "__main__":
    unittest.main()
