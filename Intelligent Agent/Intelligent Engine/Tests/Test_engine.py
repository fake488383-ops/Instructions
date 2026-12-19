"""Consolidated regression suite for Intelligent Engine."""
from __future__ import annotations
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ENGINE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE_ROOT / "Runtime"))
import Engine

# --- Tests/Test_coordination_manager.py ---
"""Tests for Engine-owned report gates, routing and task recovery decisions."""
import unittest

from Engine import (
    ALL_ENGINEERS, build_next_action, classify_issue, evaluate_engineering_gate, evaluate_qa_gate,
    validate_engineer_report,
)


def _dispatch_receipts():
    return {
        role: {
            "worker_id": f"worker-{index}", "execution_id": f"exec-{index}",
            "dispatch_session_id": "session-1",
            "started_at": "2026-12-19T10:00:00+00:00",
            "completed_at": "2026-12-19T10:05:00+00:00",
            "evidence_ref": f"dispatch-log:{index}",
        }
        for index, role in enumerate(ALL_ENGINEERS)
    }


def _ready_preflight():
    categories = {
        "capabilities": {"backend": "AVAILABLE"},
        "permission_scopes": {"workspace.write": "AVAILABLE"},
        "domain_permissions": {"write_backend": "AVAILABLE"},
        "host_tools": {"python": "AVAILABLE"},
    }
    return {
        "status": "READY", **categories,
        "required_manifest": {key: list(value) for key, value in categories.items()},
    }


def _assessment_decisions(implement=()):
    implement = set(implement)
    return {
        role: {
            "decision": "IMPLEMENT" if role in implement else "NO_ACTION_REQUIRED",
            "summary": f"{role} independently assessed the task.",
            "evidence": f"{role} assessment evidence.",
        }
        for role in ALL_ENGINEERS
    }


class CoordinationManagerTests(unittest.TestCase):
    def test_domain_engineer_report_requires_self_test_and_evidence(self):
        report = {"task_id": "t1", "engineer": "Backend Engineer", "status": "PASS",
                  "completed_work": "Fixed API", "evidence": ["api test output"],
                  "self_test": {"outcome": "PASS", "checks": ["pytest"], "evidence": ["exit 0"]}}
        self.assertEqual(validate_engineer_report(report, task_id="t1",
                         selected_engineers=["Backend Engineer"]), [])

    def test_unselected_engineer_cannot_report(self):
        report = {"task_id": "t1", "engineer": "Frontend Engineer", "status": "PASS",
                  "completed_work": "x", "evidence": ["x"],
                  "self_test": {"outcome": "PASS", "checks": ["x"], "evidence": ["x"]}}
        errors = validate_engineer_report(report, task_id="t1",
                    selected_engineers=["Backend Engineer"])
        self.assertTrue(errors)

    def test_engineering_gate_waits_for_every_selected_report(self):
        result = evaluate_engineering_gate({"task_id": "t1",
            "assessment_decisions": _assessment_decisions(["Backend Engineer", "Frontend Engineer"]),
            "selected_engineers": ["Backend Engineer", "Frontend Engineer"],
            "dispatch_receipts": _dispatch_receipts(),
            "domain_preflight": {"Backend Engineer": _ready_preflight(), "Frontend Engineer": _ready_preflight()},
            "engineer_reports": {"Backend Engineer": {"task_id": "t1", "engineer": "Backend Engineer",
                "status": "PASS", "completed_work": "Backend contribution completed.",
                "evidence": ["backend evidence"],
                "self_test": {"outcome": "PASS", "checks": ["backend test"], "evidence": ["exit 0"]}}}},
            dispatch_receipt_verifier=lambda receipt: True)
        self.assertEqual(result["status"], "WAITING_FOR_ENGINEERS")
        self.assertEqual(result["missing_reports"], ["Frontend Engineer"])

    def test_engineering_gate_requires_parallel_dispatch_receipts(self):
        result = evaluate_engineering_gate({
            "task_id": "t1",
            "assessment_decisions": _assessment_decisions(["Backend Engineer"]),
            "selected_engineers": ["Backend Engineer"],
            "domain_preflight": {"Backend Engineer": {"status": "READY"}},
        })
        self.assertEqual(result["status"], "DISPATCH_RECEIPTS_REQUIRED")
        self.assertFalse(result["passed"])

    def test_engineering_gate_blocks_implementation_without_preflight(self):
        result = evaluate_engineering_gate({"task_id": "t1", "assessment_decisions": _assessment_decisions(["Backend Engineer"]), "selected_engineers": ["Backend Engineer"], "dispatch_receipts": _dispatch_receipts(), "engineer_reports": {}}, dispatch_receipt_verifier=lambda receipt: True)
        self.assertEqual(result["status"], "PREFLIGHT_REQUIRED")
        self.assertFalse(result["passed"])

    def test_engineering_gate_requires_all_25_assessment_decisions(self):
        result = evaluate_engineering_gate({
            "task_id": "t1", "selected_engineers": [], "assessment_decisions": {}
        })
        self.assertEqual(result["status"], "WAITING_FOR_ASSESSMENTS")
        self.assertEqual(len(result["missing_assessments"]), 25)
        self.assertFalse(result["passed"])

    def test_engineering_gate_rejects_owners_not_matching_implement_decisions(self):
        result = evaluate_engineering_gate({
            "task_id": "t1",
            "assessment_decisions": _assessment_decisions(["Backend Engineer"]),
            "selected_engineers": [],
            "engineer_reports": {},
        })
        self.assertEqual(result["status"], "ASSESSMENT_INVALID")
        self.assertEqual(result["assignment_errors"][0]["expected"], ["Backend Engineer"])

    def test_final_report_lists_all_25_assessments_and_separate_owners(self):
        report = Engine.render_final_report_markdown({
            "task_id": "t1", "status": "NOT_COMPLETED",
            "assessment_decisions": _assessment_decisions(["Backend Engineer"]),
            "selected_engineers": ["Backend Engineer"],
        })
        for role in ALL_ENGINEERS:
            self.assertIn(role, report)
        self.assertIn("## Implementation Contributors", report)
        self.assertIn("Backend Engineer", report)

    def test_host_problem_routes_to_connected_ai_agent(self):
        self.assertEqual(classify_issue(None)["owner"], "Connected AI Agent")
        self.assertEqual(classify_issue("Backend Engineer")["owner"], "Backend Engineer")

    def test_qa_failure_creates_engine_owned_repair_assignment(self):
        task = {"task_id": "t1",
            "assessment_decisions": _assessment_decisions(["Backend Engineer"]),
            "selected_engineers": ["Backend Engineer"],
            "dispatch_receipts": _dispatch_receipts(),
            "domain_preflight": {"Backend Engineer": {"status": "READY"}},
            "engineer_reports": {"Backend Engineer": {"task_id": "t1", "engineer": "Backend Engineer",
                "status": "PASS", "completed_work": "Backend implementation completed.",
                "evidence": ["implementation evidence"],
                "self_test": {"outcome": "PASS", "checks": ["backend tests"], "evidence": ["exit code 0"]}},
            "qa": {"automation": {"status": "FAIL", "evidence": "test output",
                "findings": [{"responsible_engineer": "Backend Engineer",
                    "summary": "Fix API response", "evidence": "failing assertion"}]},
                "manual": {"status": "PASS", "evidence": "E2E passed"}}}
        decision = build_next_action(task)
        self.assertEqual(decision["status"], "DISPATCH_RECEIPTS_INVALID")
        self.assertEqual(decision["next_owner"], "Intelligent Agent")
        self.assertFalse(decision["engineering_gate"]["passed"])


    def test_qa_gate_rejects_pass_labels_without_execution_evidence(self):
        task = {"qa": {
            "automation": {"status": "PASS", "checks": ["pytest"], "evidence": "All tests passed."},
            "manual": {"status": "PASS", "checks": ["launch"], "evidence": "Application launched."},
        }}
        result = evaluate_qa_gate(task)
        self.assertEqual(result["status"], "REPAIR_REQUIRED")
        self.assertEqual(len(result["failures"]), 2)

    def test_qa_gate_requires_real_commands_and_application_interactions(self):
        import json
        task = {"qa": {
            "automation": {"status": "PASS", "checks": ["pytest"], "evidence": json.dumps({
                "commands": [{"command": "python -m pytest", "working_directory": "project",
                              "exit_code": 0, "passed": 12, "failed": 0}]
            })},
            "manual": {"status": "PASS", "checks": ["launch", "workflow"], "evidence": json.dumps({
                "launch": {"artifact_path": "build/App.exe", "attempted": True, "result": "PASS", "pid": 4321},
                "interactions": [{"action": "startup and primary workflow", "result": "PASS", "evidence": "Main window opened and primary workflow completed"}]
            })},
        }}
        result = evaluate_qa_gate(task)
        self.assertEqual(result["status"], "PASS")

# --- Tests/Test_fast_workflow.py ---
"""Tests for fast development and readiness recovery workflow contracts."""
import unittest
from unittest.mock import patch

import Engine as workflow
class FastWorkflowTests(unittest.TestCase):
    @patch("Engine.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("Engine.create_plan", return_value={"task": {"task_id": "test-1"}})
    def test_development_returns_fast_parallel_contract(self, _plan, _cleanup):
        result = workflow.prepare_workflow("Build a small feature")

        self.assertEqual(result["mode"], "DEVELOPMENT")
        self.assertEqual(result["status"], "EXECUTION_CONTRACT_READY")
        contract = result["execution_contract"]
        self.assertEqual(contract["profile"], "ALL_25_ASSESS_CANONICAL_ORDER")
        self.assertIn("all 25 Engineers", contract["engineer_selection"])
        self.assertTrue(any("parallel" in rule.lower() for rule in contract["execution_rules"]))
        self.assertTrue(any("QA Automation Engineer" in rule and "QA Testing Engineer" in rule
                            for rule in contract["execution_rules"]))
        self.assertIn("not proof", contract["execution_claim"])

    @patch("Engine.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("Engine.evaluate_readiness_from_file",
           return_value={"status": "VERIFICATION_INCOMPLETE", "development_ready": False})
    def test_follow_agents_includes_engine_owned_repair_retest_contract(self, _readiness, _cleanup):
        result = workflow.prepare_workflow("Follow AGENTS.md")

        self.assertEqual(result["mode"], "READINESS_ONLY")
        self.assertFalse(result["development_ready"])
        self.assertNotIn("execution_contract", result)
        recovery = result["recovery_contract"]
        self.assertEqual(recovery["recovery_owner"], "Intelligent Agent")
        self.assertEqual(recovery["execution_owner"], "Connected IDE AI Agent through existing MCP host capabilities")
        self.assertTrue(any("repair" in rule.lower() and "retest" in rule.lower()
                            for rule in recovery["policy"]))
        self.assertIn("Do not repeat an unchanged failed command.", recovery["policy"])
        self.assertIn("Development Ready", recovery["policy"][-2])

    @patch("Engine.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("Engine.evaluate_readiness_from_file",
           return_value={"status": "READY_FOR_DEVELOPMENT", "development_ready": True})
    def test_follow_agents_keeps_readiness_only_when_ready(self, _readiness, _cleanup):
        result = workflow.prepare_workflow("Follow AGENTS.md")

        self.assertEqual(result["mode"], "READINESS_ONLY")
        self.assertTrue(result["development_ready"])
        self.assertIn("recovery_contract", result)


    def test_follow_agents_returns_executable_sequence_for_connected_agent(self):
        with patch("Engine.run_due_cleanup", return_value={"status": "SKIPPED"}), patch(
            "workflow.evaluate_readiness_from_file",
            return_value={
                "status": "VERIFICATION_INCOMPLETE", "development_ready": False,
                "engineers": {"missing_or_failed": ["Architecture Engineer"]},
                "runtime_checks": {"missing_or_failed": ["qa_testing"]},
            },
        ):
            result = workflow.prepare_workflow("Follow AGENTS.md")
        directive = result["execution_directive"]
        self.assertTrue(directive["automatic_execution_required"])
        self.assertEqual(directive["protected_files"], ["AGENTS.md"])
        self.assertEqual(directive["roles_to_process_now"], ["Architecture Engineer"])
        self.assertEqual(directive["runtime_checks_to_process_now"], ["qa_testing"])
        self.assertEqual(len(directive["engineer_order"]), 25)
        self.assertIn("Do not ask the user to run a second prompt", directive["must_not"][0])
        self.assertIn("record_engineer_readiness", directive["sequence"][2]["action"])

    def test_empty_prompt_is_rejected(self):
        with self.assertRaises(ValueError):
            workflow.prepare_workflow("   ")

# --- Tests/Test_learning_manager.py ---
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sys
ENGINE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE_ROOT / "Runtime"))
import Engine as learning_manager
class LearningManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        root = Path(self.temp.name)
        self.lessons = root / "verified_lessons.json"
        self.proposals = root / "improvement_proposals.json"
        self.patches = [
            patch.object(learning_manager, "LESSONS_PATH", self.lessons),
            patch.object(learning_manager, "PROPOSALS_PATH", self.proposals),
        ]
        for item in self.patches:
            item.start()

    def tearDown(self):
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def test_unverified_lesson_is_rejected(self):
        with self.assertRaises(ValueError):
            learning_manager.record_verified_lesson(
                "T-1", "signature", "lesson", ["log"], {"status": "FAIL", "checks": []}
            )

    def test_verified_lesson_is_persisted(self):
        result = learning_manager.record_verified_lesson(
            "T-2", "build-failure", "Pin the compatible compiler version",
            ["build log", "successful rebuild"],
            {"status": "PASS", "checks": [{"name": "rebuild", "result": "PASS", "evidence": "exit code 0"}]},
        )
        self.assertEqual(result["status"], "RECORDED")
        self.assertTrue(self.lessons.is_file())

    def test_proposal_needs_passing_regression_before_promotion(self):
        learning_manager.propose_improvement(
            "IMP-1", "workflow", "Improve recovery diagnosis", "Repeated root cause observed",
            ["three verified task outcomes"], ["run Engine unit tests"], "commit:abc123",
        )
        with self.assertRaises(ValueError):
            learning_manager.promote_improvement("IMP-1", {"status": "FAIL", "checks": []})
        result = learning_manager.promote_improvement("IMP-1", {
            "status": "PASS",
            "checks": [{"command": "python -m unittest", "working_directory": ".", "exit_code": 0,
                        "passed": 12, "failed": 0}],
        })
        self.assertEqual(result["status"], "PROMOTED")

    def test_protected_policy_cannot_be_self_modified(self):
        with self.assertRaises(PermissionError):
            learning_manager.propose_improvement(
                "IMP-2", "permissions", "Change permissions", "No", ["evidence"], ["test"], "rollback"
            )

# --- Tests/Test_policy_and_lifecycle.py ---
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ENGINE_ROOT = Path(__file__).resolve().parents[1]
TEST_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE_ROOT / "Runtime"))
import Engine as lifecycle_manager
import Engine as qa_manager
import Engine as report_manager
import Engine as readiness_manager
import Engine as workflow
from Engine import may_remove_tool, record_tool_usage, unused_tool_candidates


class ToolUsagePolicyTests(unittest.TestCase):
    def test_tool_manager_root_and_retention_limit_are_authoritative(self):
        self.assertEqual(lifecycle_manager.MANAGED_DEPENDENCIES_ROOT, "Intelligent Agent/Tool Manager")
        self.assertEqual(lifecycle_manager.UNUSED_TOOL_RETENTION_DAYS, 30)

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
            runtime = engine_root / "Runtime"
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
                        "implementation_status": "NOT_PRESENT",
                        "domain_readiness": "READY_WITH_CONDITIONS",
                        "domain_test_status": "PASS",
                        "domain_state": f"Inspected {role} domain; no product change required for readiness fixture",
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

    def test_domain_not_ready_or_failed_applicable_test_blocks_development_ready(self):
        import json
        session = self._complete_session()
        evidence = json.loads(session["engineer_checks"]["Backend Engineer"]["evidence"])
        evidence["domain_readiness"] = "NOT_READY"
        session["engineer_checks"]["Backend Engineer"]["evidence"] = json.dumps(evidence)
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Backend Engineer", result["engineer_domain_readiness"]["blocked_or_incomplete"])

        session = self._complete_session()
        evidence = json.loads(session["engineer_checks"]["Frontend Engineer"]["evidence"])
        evidence["domain_test_status"] = "FAIL"
        session["engineer_checks"]["Frontend Engineer"]["evidence"] = json.dumps(evidence)
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Frontend Engineer", result["engineer_domain_readiness"]["blocked_or_incomplete"])

    def test_domain_test_not_applicable_requires_discovery_evidence(self):
        import json
        session = self._complete_session()
        evidence = json.loads(session["engineer_checks"]["Frontend Engineer"]["evidence"])
        evidence["domain_test_status"] = "NOT_APPLICABLE"
        evidence["test_not_applicable_reason"] = "No frontend test target exists."
        evidence["discovery_evidence"] = "Inspected repository tree and package manifests; no frontend test target found."
        session["engineer_checks"]["Frontend Engineer"]["evidence"] = json.dumps(evidence)
        result = readiness_manager.evaluate_readiness(session)
        self.assertTrue(result["development_ready"])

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

if __name__ == '__main__':
    unittest.main()
