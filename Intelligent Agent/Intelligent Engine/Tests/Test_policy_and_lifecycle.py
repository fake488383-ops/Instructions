from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ENGINE_ROOT = Path(__file__).resolve().parents[1]
TEST_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE_ROOT))

import lifecycle_manager
import qa_manager
import report_manager
import readiness_manager
import workflow
from tool_manager import may_remove_tool, record_tool_usage, unused_tool_candidates


class ToolUsagePolicyTests(unittest.TestCase):
    def test_records_real_use_and_flags_only_after_30_days(self):
        with tempfile.TemporaryDirectory(dir=TEST_ROOT) as directory:
            metadata = Path(directory) / "tool_usage.json"
            used_at = datetime(2026, 1, 1, tzinfo=timezone.utc)
            record_tool_usage(
                "pytest", "QA Automation Engineer", "/host/python/Scripts/pytest.exe", "9.0",
                install_scope="project-host", task_id="IS-QA-001",
                verification_evidence="pytest --version and real test invocation passed",
                consumers=["QA Automation Engineer"], now=used_at, metadata_path=metadata,
            )
            self.assertEqual(unused_tool_candidates(now=used_at + timedelta(days=29), metadata_path=metadata), [])
            candidates = unused_tool_candidates(now=used_at + timedelta(days=30, minutes=1), metadata_path=metadata)
            self.assertEqual(len(candidates), 1)
            self.assertTrue(candidates[0]["candidate_for_review"])

    def test_removal_requires_all_safety_checks(self):
        self.assertTrue(may_remove_tool(days_unused=30, active_consumers=0, active_tasks=0, dependencies_present=False, project_references_present=False, rollback_required=False, task_requirements_present=False))
        self.assertFalse(may_remove_tool(days_unused=29, active_consumers=0, active_tasks=0, dependencies_present=False, project_references_present=False, rollback_required=False, task_requirements_present=False))
        self.assertFalse(may_remove_tool(days_unused=45, active_consumers=1, active_tasks=0, dependencies_present=False, project_references_present=False, rollback_required=False, task_requirements_present=False))
        self.assertFalse(may_remove_tool(days_unused=45, active_consumers=0, active_tasks=1, dependencies_present=False, project_references_present=False, rollback_required=False, task_requirements_present=False))
        self.assertFalse(may_remove_tool(days_unused=45, active_consumers=0, active_tasks=0, dependencies_present=True, project_references_present=False, rollback_required=False, task_requirements_present=False))
        self.assertFalse(may_remove_tool(days_unused=45, active_consumers=0, active_tasks=0, dependencies_present=False, project_references_present=True, rollback_required=False, task_requirements_present=False))
        self.assertFalse(may_remove_tool(days_unused=45, active_consumers=0, active_tasks=0, dependencies_present=False, project_references_present=False, rollback_required=True, task_requirements_present=False))
        self.assertFalse(may_remove_tool(days_unused=45, active_consumers=0, active_tasks=0, dependencies_present=False, project_references_present=False, rollback_required=False, task_requirements_present=True))


class LifecycleDueCheckTests(unittest.TestCase):
    def test_due_cleanup_runs_once_per_24_hour_window(self):
        with tempfile.TemporaryDirectory(dir=TEST_ROOT) as directory:
            base = Path(directory)
            engine_root = base / "Intelligent Agent" / "Intelligent Engine"
            runtime = engine_root / "runtime"
            reports = runtime / "reports"
            tasks = runtime / "tasks"
            temporary = runtime / "temp"
            logs = runtime / "logs"
            artifacts = runtime / "artifacts"
            for folder in (reports, tasks, temporary, logs, artifacts):
                folder.mkdir(parents=True, exist_ok=True)
            expired = logs / "expired.log"
            expired.write_text("old", encoding="utf-8")
            now = datetime(2026, 3, 1, tzinfo=timezone.utc)
            old_timestamp = (now - timedelta(days=31)).timestamp()
            import os
            os.utime(expired, (old_timestamp, old_timestamp))
            state_path = runtime / "lifecycle" / "cleanup_state.json"
            with (
                patch.object(lifecycle_manager, "AGENT_ROOT", engine_root),
                patch.object(lifecycle_manager, "RUNTIME_ROOT", runtime),
                patch.object(lifecycle_manager, "REPORTS_ROOT", reports),
                patch.object(lifecycle_manager, "TASKS_ROOT", tasks),
                patch.object(lifecycle_manager, "TEMP_ROOT", temporary),
                patch.object(lifecycle_manager, "LOGS_ROOT", logs),
                patch.object(lifecycle_manager, "ARTIFACTS_ROOT", artifacts),
                patch.object(lifecycle_manager, "CLEANUP_STATE_PATH", state_path),
            ):
                first = lifecycle_manager.run_due_cleanup(now)
                second = lifecycle_manager.run_due_cleanup(now + timedelta(hours=1))
            self.assertEqual(first["status"], "PASS")
            self.assertFalse(expired.exists())
            self.assertEqual(second["status"], "NOT_DUE")



class QAGateAndReportTests(unittest.TestCase):
    def test_only_selected_engineers_are_required_for_final_qa(self):
        engineer = {
            "engineer": "Frontend Engineer",
            "status": "PASS",
            "self_test": {"outcome": "PASS", "checks": ["component test"], "evidence": ["test output"]},
        }
        automation = {
            "status": "PASS",
            "final_qa": {"kind": "AUTOMATED_FINAL_QA", "outcome": "PASS", "checks": ["suite"], "evidence": ["pytest output"]},
        }
        manual = {
            "status": "PASS",
            "final_qa": {"kind": "MANUAL_FINAL_QA", "outcome": "PASS", "checks": ["UI flow"], "evidence": ["browser recording"]},
        }
        result = qa_manager.qa_gate([engineer], automation, manual)
        self.assertEqual(result["status"], "PASS")
        self.assertTrue(result["ready_for_final_qa"])

    def test_not_applicable_requires_a_reason_and_evidence(self):
        engineer = {
            "engineer": "Backend Engineer",
            "status": "NO_CHANGE",
            "rationale": "Task contains no backend work.",
        }
        automation = {
            "status": "NOT_APPLICABLE",
            "final_qa": {
                "kind": "AUTOMATED_FINAL_QA", "outcome": "NOT_APPLICABLE",
                "reason": "No executable software changed.", "evidence": ["scope review"],
            },
        }
        manual = {
            "status": "PASS",
            "final_qa": {"kind": "MANUAL_FINAL_QA", "outcome": "PASS", "checks": ["review"], "evidence": ["review notes"]},
        }
        self.assertEqual(qa_manager.qa_gate([engineer], automation, manual)["status"], "PASS")
        automation["final_qa"].pop("reason")
        self.assertEqual(qa_manager.qa_gate([engineer], automation, manual)["status"], "BLOCKED")

    def test_final_report_is_markdown_output_not_a_file(self):
        qa = {"status": "PASS", "results": {"QA Automation Engineer": {"status": "PASS"}, "QA Testing Engineer": {"status": "PASS"}}}
        report = report_manager.build_final_report(
            {"task_id": "IS-TEST", "prompt": "Test task"},
            {"status": "PASS"}, qa, [{"evidence": "checks passed"}],
        )
        self.assertEqual(report["status"], "COMPLETED")
        self.assertIn("# Task Final Report", report["markdown"])
        self.assertIn("| Section | Details |", report["markdown"])
        self.assertFalse(report["suggestions"]["valid"])
        complete_report = report_manager.build_final_report(
            {"task_id": "IS-TEST-2", "prompt": "Test task", "suggestions": [f"Suggestion {i}" for i in range(7)]},
            {"status": "PASS"}, qa, [],
        )
        self.assertTrue(complete_report["suggestions"]["valid"])


class ReadinessGateTests(unittest.TestCase):
    def _complete_session(self):
        return {
            "local_audit": {"status": "PASS", "checked_at": "2026-12-16T10:01:00+00:00"},
            "agent_connection": {"status": "PASS", "client_name": "Kilo Code", "verified_at": "2026-12-16T10:00:00+00:00"},
            "engineer_checks": {
                role: {
                    "status": "PASS",
                    "evidence": __import__("json").dumps({
                        "role": role, "execution_id": f"activation-{index}",
                        "activation": f"Distinct {role} assessment response",
                        "actions": [f"Read {role} domain profile", f"Performed {role} scoped assessment"],
                        "checks": [{"name": f"{role} domain check", "result": "PASS",
                                    "evidence": f"Observed role-specific result for {role}"}],
                        "result": "PASS",
                    }),
                    "recorded_at": "2026-12-16T10:02:00+00:00",
                }
                for index, role in enumerate(readiness_manager.ENGINEER_NAMES)
            },
            "runtime_checks": {
                name: {
                    "status": "PASS",
                    "evidence": __import__("json").dumps(
                        {"commands": [{"command": "pytest tests", "working_directory": ".",
                                       "exit_code": 0, "passed": 3, "failed": 0}]}
                        if name == "qa_automation" else
                        {"launch": {"artifact_path": "app.exe", "attempted": True, "result": "PASS", "pid": 1234},
                         "interactions": [{"action": "Open main window", "result": "PASS", "evidence": "Window visible"}]}
                        if name in {"qa_testing", "desktop_application_launch_and_gui_smoke_test"} else
                        {"action": f"Executed {name}", "result": "PASS", "evidence": f"Captured result for {name}"}
                    ),
                    "recorded_at": "2026-12-16T10:03:00+00:00",
                }
                for name in readiness_manager.REQUIRED_RUNTIME_CHECKS
            },
        }

    def test_ready_requires_all_25_and_all_runtime_checks(self):
        session = self._complete_session()
        session["runtime_checks"]["desktop_application_launch_and_gui_smoke_test"] = {
            "status": "NOT_APPLICABLE",
            "evidence": __import__("json").dumps({"not_applicable": True, "discovery_evidence": "No desktop target found in the inspected project."}),
            "recorded_at": "2026-12-16T10:03:00+00:00"
        }
        result = readiness_manager.evaluate_readiness(session)
        self.assertTrue(result["development_ready"])
        self.assertEqual(result["engineers"]["passed"], 25)

    def test_engineer_activation_requires_unique_role_specific_evidence(self):
        import json
        session = self._complete_session()
        frontend = json.loads(session["engineer_checks"]["Frontend Engineer"]["evidence"])
        backend = json.loads(session["engineer_checks"]["Backend Engineer"]["evidence"])
        frontend["execution_id"] = backend["execution_id"]
        session["engineer_checks"]["Frontend Engineer"]["evidence"] = json.dumps(frontend)
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertEqual(result["engineers"]["passed"], 0)

    def test_prose_only_engineer_pass_is_rejected(self):
        session = self._complete_session()
        session["engineer_checks"]["Robotics Engineer"]["evidence"] = "Engineer activated successfully"
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Robotics Engineer", result["engineers"]["missing_or_failed"])

    def test_no_change_or_missing_engineer_activation_blocks_ready(self):
        session = self._complete_session()
        session["engineer_checks"]["Robotics Engineer"]["status"] = "NO_CHANGE"
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Robotics Engineer", result["engineers"]["missing_or_failed"])

    def test_engineer_activation_must_follow_canonical_order(self):
        session = self._complete_session()
        session["engineer_checks"] = dict(reversed(list(session["engineer_checks"].items())))
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertFalse(result["engineers"]["order_valid"])

    def test_old_engineer_evidence_before_latest_handshake_is_stale(self):
        session = self._complete_session()
        session["engineer_checks"]["Frontend Engineer"]["recorded_at"] = "2026-12-16T09:59:00+00:00"
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Frontend Engineer", result["engineers"]["missing_or_failed"])


class WorkflowRoutingTests(unittest.TestCase):
    def test_follow_agents_command_runs_readiness_only(self):
        readiness = {"status": "VERIFICATION_INCOMPLETE", "development_ready": False}
        with (
            patch.object(workflow, "run_due_cleanup", return_value={"status": "NOT_DUE"}),
            patch.object(workflow, "evaluate_readiness_from_file", return_value=readiness),
        ):
            result = workflow.prepare_workflow("Follow AGENTS.md")
        self.assertEqual(result["mode"], "READINESS_ONLY")
        self.assertFalse(result["development_ready"])
        self.assertNotIn("plan", result)


class QARepairLoopPlanningTests(unittest.TestCase):
    def test_qa_findings_are_assigned_by_engine_and_both_qa_roles_retest(self):
        results = {
            "QA Automation Engineer": {
                "status": "FAIL",
                "final_qa": {"findings": [{
                    "id": "AUTO-1", "responsible_engineer": "Backend Engineer",
                    "summary": "API response validation failed", "evidence": "Automated test output",
                }]},
            },
            "QA Testing Engineer": {
                "status": "FAIL",
                "final_qa": {"findings": [{
                    "id": "MAN-1", "responsible_engineer": "Frontend Engineer",
                    "summary": "Form error state is missing", "evidence": "Reproduction steps and screenshot",
                }]},
            },
        }
        plan = qa_manager.build_repair_plan(results)
        self.assertEqual(plan["status"], "REPAIR_REQUIRED")
        self.assertIn("Backend Engineer", plan["assignments"])
        self.assertIn("Frontend Engineer", plan["assignments"])
        self.assertEqual(plan["qa_retest_roles_after_repairs"], list(qa_manager.QA_ROLES))

    def test_unowned_qa_finding_blocks_repair_assignment(self):
        results = {
            "QA Automation Engineer": {
                "status": "FAIL",
                "final_qa": {"findings": [{
                    "id": "AUTO-2", "summary": "Unknown defect", "evidence": "Test output",
                }]},
            },
            "QA Testing Engineer": {"status": "PASS", "final_qa": {
                "kind": "MANUAL_FINAL_QA", "outcome": "PASS", "checks": ["smoke"], "evidence": ["manual result"],
            }},
        }
        plan = qa_manager.build_repair_plan(results)
        self.assertEqual(plan["status"], "BLOCKED")
        self.assertEqual(plan["qa_retest_roles_after_repairs"], [])

    def test_both_qa_roles_reactivate_only_after_engineer_fix_evidence(self):
        blocked = qa_manager.build_retest_plan([{
            "engineer": "Backend Engineer", "status": "FAIL", "evidence": "",
        }], required_engineers=["Backend Engineer"])
        self.assertEqual(blocked["status"], "REPAIR_STILL_REQUIRED")
        ready = qa_manager.build_retest_plan([{
            "engineer": "Backend Engineer", "status": "PASS", "evidence": "Backend regression passed",
        }], required_engineers=["Backend Engineer"])
        self.assertEqual(ready["status"], "READY_FOR_QA_RETEST")
        self.assertEqual(ready["qa_roles"], list(qa_manager.QA_ROLES))
        missing = qa_manager.build_retest_plan(
            [{"engineer": "Backend Engineer", "status": "PASS", "evidence": "Backend passed"}],
            required_engineers=["Backend Engineer", "Frontend Engineer"],
        )
        self.assertEqual(missing["status"], "REPAIR_STILL_REQUIRED")


if __name__ == "__main__":
    unittest.main()
