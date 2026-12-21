"""Consolidated regression suite for Brain."""
from __future__ import annotations
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ENGINE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE_ROOT / "Runtime"))
import Brain

# --- Tests/Test_coordination_manager.py ---
"""Tests for Brain-owned report gates, routing and task recovery decisions."""
import unittest

from Brain import (
    build_next_action, classify_issue, evaluate_activation_gate, evaluate_assessment_gate, evaluate_engineering_gate, evaluate_qa_gate,
    validate_engineer_report,
)



class DependencyExecutionClearanceTests(unittest.TestCase):
    def _assessment(self, engineer, dependencies):
        return {"stage": "assessment", "actor": engineer, "status": "PASS",
                "evidence": __import__("json").dumps({
                    "decision": "APPLICABLE", "findings": ["reviewed"], "risks": [],
                    "missing_requirements": [], "improvement_proposals": [],
                    "technical_plan": ["Implement own domain deliverable"],
                    "planned_files": [f"{engineer.split()[0].lower()}/owned_file.py"],
                    "execution_dependencies": dependencies,
                })}

    def _complete_global_assessments(self, task):
        roles = list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES)
        existing = {item["actor"] for item in task["activities"]}
        task["activities"].extend(self._assessment(role, []) for role in roles if role not in existing)
        task["activities"] = (
            [{"stage": "activation", "actor": role, "status": "PASS", "evidence": "Role activated and ready"}
             for role in roles] + task["activities"]
        )
        task["activated_engineers"] = roles
        return task

    def test_dependent_engineer_waits_for_architecture_approval(self):
        task = self._complete_global_assessments({"selected_engineers": ["Architecture Engineer", "Backend Engineer"],
                "activities": [
                    self._assessment("Architecture Engineer", []),
                    self._assessment("Backend Engineer", [{
                        "engineer": "Architecture Engineer",
                        "deliverable": "Approved system architecture",
                        "required_state": "APPROVED",
                    }]),
                ]})
        waiting = Brain.evaluate_execution_clearances(task)
        states = {item["engineer"]: item["state"] for item in waiting["clearances"]}
        self.assertEqual(states["Architecture Engineer"], "READY_TO_START")
        self.assertEqual(states["Backend Engineer"], "WAITING_FOR_DEPENDENCIES")
        approved = Brain.evaluate_execution_clearances(task, completed_deliverables=[{
            "engineer": "Architecture Engineer", "deliverable": "Approved system architecture",
            "status": "APPROVED", "evidence": "Architecture decision record approved",
        }])
        states = {item["engineer"]: item["state"] for item in approved["clearances"]}
        self.assertEqual(states["Backend Engineer"], "READY_TO_START")

    def test_circular_engineer_dependencies_are_blocked(self):
        task = self._complete_global_assessments({"selected_engineers": ["Architecture Engineer", "Backend Engineer"],
                "activities": [
                    self._assessment("Architecture Engineer", [{
                        "engineer": "Backend Engineer", "deliverable": "Backend contract",
                    }]),
                    self._assessment("Backend Engineer", [{
                        "engineer": "Architecture Engineer", "deliverable": "System architecture",
                    }]),
                ]})
        result = Brain.evaluate_execution_clearances(task)
        states = {item["engineer"]: item["state"] for item in result["clearances"]}
        self.assertEqual(states["Architecture Engineer"], "BLOCKED")
        self.assertEqual(states["Backend Engineer"], "BLOCKED")

    def test_intelligent_agent_can_add_an_inferred_architecture_dependency(self):
        task = self._complete_global_assessments({"selected_engineers": ["Architecture Engineer", "Backend Engineer"],
                "activities": [
                    self._assessment("Architecture Engineer", []),
                    self._assessment("Backend Engineer", []),
                ]})
        inferred = [{
            "engineer": "Backend Engineer",
            "prerequisite_engineer": "Architecture Engineer",
            "deliverable": "Approved system architecture",
            "required_state": "APPROVED",
            "reason": "Backend API boundaries depend on the system architecture.",
            "evidence": "Backend plan references the architecture-owned API boundary.",
        }]
        waiting = Brain.evaluate_execution_clearances(task, coordination_dependencies=inferred)
        states = {item["engineer"]: item["state"] for item in waiting["clearances"]}
        self.assertEqual(states["Architecture Engineer"], "READY_TO_START")
        self.assertEqual(states["Backend Engineer"], "WAITING_FOR_DEPENDENCIES")




class CoordinationManagerTests(unittest.TestCase):
    def test_activation_gate_requires_all_25_activation_acknowledgements(self):
        task = {"activated_engineers": list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES),
                "activities": [{"stage": "activation", "actor": role, "status": "PASS", "evidence": "Role activated"} for role in ["Frontend Engineer", "QA Testing Engineer"]]}
        result = evaluate_activation_gate(task)
        self.assertEqual(result["status"], "WAITING_FOR_ACTIVATION")
        self.assertEqual(len(result["missing"]), 23)
        task["activities"] = [{"stage": "activation", "actor": role, "status": "PASS", "evidence": "Role activated"} for role in task["activated_engineers"]]
        self.assertEqual(evaluate_activation_gate(task)["status"], "PASS")

    def test_engineering_report_validation_is_separate_from_global_start_gate(self):
        report = {"task_id": "t1", "engineer": "Backend Engineer", "status": "PASS",
                  "completed_work": "Implemented backend deliverable", "evidence": ["diff inspected"],
                  "domain_scope": {"assigned_domain": "Backend Engineer", "in_scope_deliverables": ["Backend deliverable"],
                      "out_of_scope_domains": ["Frontend Engineer"], "cross_domain_changes": [], "scope_violation": False},
                  "self_test": {"outcome": "PASS", "checks": ["unit tests"], "evidence": ["exit 0"]}}
        result = evaluate_engineering_gate({"task_id": "t1", "selected_engineers": ["Backend Engineer"],
            "engineer_reports": {"Backend Engineer": report}})
        self.assertEqual(result["status"], "PASS")

    def test_assessment_gate_requires_all_25_before_any_implementation(self):
        roles = list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES)
        task = {"activated_engineers": roles, "activities": (
            [{"stage": "activation", "actor": role, "status": "PASS", "evidence": "Role activated and ready"}
             for role in roles]
            + [{"stage": "assessment", "actor": role, "status": "PASS",
                "evidence": __import__("json").dumps({"decision": "APPLICABLE", "findings": ["reviewed"], "risks": [],
                    "missing_requirements": [], "improvement_proposals": [],
                    **({"technical_plan": ["Domain plan"], "execution_dependencies": [], "planned_files": []} if role not in Brain.QA_ROLES else {})})}
               for role in roles[:-1]]
        )}
        result = evaluate_assessment_gate(task)
        self.assertEqual(result["status"], "WAITING_FOR_ASSESSMENTS")
        clearance = Brain.evaluate_execution_clearances({
            "activated_engineers": roles, "selected_engineers": ["Architecture Engineer"],
            "activities": task["activities"],
        })
        self.assertEqual(clearance["status"], "WAITING_FOR_ASSESSMENTS")
        self.assertFalse(clearance["implementation_authorized"])
        task["activities"].append({"stage": "assessment", "actor": roles[-1], "status": "PASS",
            "evidence": __import__("json").dumps({"decision": "APPLICABLE", "findings": ["QA scope"], "risks": [],
                "missing_requirements": [], "improvement_proposals": []})})
        self.assertEqual(evaluate_assessment_gate(task)["status"], "PASS")
        task["selected_engineers"] = ["Architecture Engineer"]
        clearance = Brain.evaluate_execution_clearances(task)
        self.assertNotEqual(clearance["status"], "WAITING_FOR_ASSESSMENTS")
        self.assertTrue(clearance.get("implementation_authorized", True) is not False)

    def test_domain_engineer_report_requires_self_test_and_evidence(self):
        report = {"task_id": "t1", "engineer": "Backend Engineer", "status": "PASS",
                  "completed_work": "Fixed API", "evidence": ["api test output"],
                  "domain_scope": {"assigned_domain": "Backend Engineer",
                      "in_scope_deliverables": ["Backend API fix"],
                      "out_of_scope_domains": ["Architecture Engineer", "Performance Engineer"],
                      "cross_domain_changes": [], "scope_violation": False},
                  "self_test": {"outcome": "PASS", "checks": ["pytest"], "evidence": ["exit 0"]}}
        self.assertEqual(validate_engineer_report(report, task_id="t1",
                         selected_engineers=["Backend Engineer"]), [])

    def test_engineering_report_rejects_cross_domain_changes(self):
        report = {"task_id": "t1", "engineer": "Backend Engineer", "status": "PASS",
                  "completed_work": "Changed backend and performance strategy", "evidence": ["diff"],
                  "domain_scope": {"assigned_domain": "Backend Engineer",
                      "in_scope_deliverables": ["Backend API"], "out_of_scope_domains": ["Performance Engineer"],
                      "cross_domain_changes": ["Performance strategy"], "scope_violation": False},
                  "self_test": {"outcome": "PASS", "checks": ["pytest"], "evidence": ["exit 0"]}}
        errors = validate_engineer_report(report, task_id="t1", selected_engineers=["Backend Engineer"])
        self.assertTrue(any("Cross-domain implementation is prohibited" in item for item in errors))

    def test_unselected_engineer_cannot_report(self):
        report = {"task_id": "t1", "engineer": "Frontend Engineer", "status": "PASS",
                  "completed_work": "x", "evidence": ["x"],
                  "self_test": {"outcome": "PASS", "checks": ["x"], "evidence": ["x"]}}
        errors = validate_engineer_report(report, task_id="t1",
                    selected_engineers=["Backend Engineer"])
        self.assertTrue(errors)

    def test_engineering_gate_waits_for_every_selected_report(self):
        assessments = [{"stage": "assessment", "actor": role, "status": "PASS",
                        "evidence": __import__("json").dumps({"decision": "APPLICABLE", "findings": ["reviewed"], "risks": [], "missing_requirements": [], "improvement_proposals": [], "technical_plan": ["Review and plan domain-owned work"], "execution_dependencies": [], "planned_files": []})}
                       for role in Brain.ENGINEER_NAMES]
        result = evaluate_engineering_gate({"task_id": "t1", "activities": assessments,
            "activated_engineers": list(Brain.ENGINEER_NAMES),
            "selected_engineers": ["Backend Engineer", "Frontend Engineer"],
            "engineer_reports": {"Backend Engineer": {"task_id": "t1", "engineer": "Backend Engineer",
                "domain_scope": {"assigned_domain": "Backend Engineer", "in_scope_deliverables": ["Backend task assessment"], "out_of_scope_domains": ["Performance Engineer"], "cross_domain_changes": [], "scope_violation": False}, "status": "NO_CHANGE", "rationale": "No backend work required."}}})
        self.assertEqual(result["status"], "WAITING_FOR_ENGINEERS")
        self.assertEqual(result["missing_reports"], ["Frontend Engineer"])

    def test_host_problem_routes_to_connected_ai_agent(self):
        self.assertEqual(classify_issue(None)["owner"], "Connected AI Agent")
        self.assertEqual(classify_issue("Backend Engineer")["owner"], "Backend Engineer")

    def test_qa_failure_creates_engine_owned_repair_assignment(self):
        activation_activities = [
            {
                "stage": "activation",
                "actor": role,
                "status": "PASS",
                "evidence": "Role activated",
            }
            for role in list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES)
        ]
        assessment_activities = []
        for role in list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES):
            payload = {
                "decision": "APPLICABLE",
                "findings": ["reviewed"],
                "risks": [],
                "missing_requirements": [],
                "improvement_proposals": [],
            }
            if role not in Brain.QA_ROLES:
                payload.update({
                    "technical_plan": ["Review and plan domain-owned work"],
                    "execution_dependencies": [],
                    "planned_files": [],
                })
            assessment_activities.append({
                "stage": "assessment",
                "actor": role,
                "status": "PASS",
                "evidence": __import__("json").dumps(payload),
            })

        task = {
            "task_id": "t1",
            "selected_engineers": ["Backend Engineer"],
            "activated_engineers": list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES),
            "activities": activation_activities + assessment_activities,
            "engineer_reports": {
                "Backend Engineer": {
                    "task_id": "t1",
                    "engineer": "Backend Engineer",
                    "domain_scope": {
                        "assigned_domain": "Backend Engineer",
                        "in_scope_deliverables": ["Backend task assessment"],
                        "out_of_scope_domains": ["Performance Engineer"],
                        "cross_domain_changes": [],
                        "scope_violation": False,
                    },
                    "status": "NO_CHANGE",
                    "rationale": "No backend work required.",
                }
            },
            "qa": {
                "automation": {
                    "status": "FAIL",
                    "evidence": "test output",
                    "findings": [{
                        "responsible_engineer": "Backend Engineer",
                        "summary": "Fix API response",
                        "evidence": "failing assertion",
                    }],
                },
                "manual": {"status": "PASS", "evidence": "E2E passed"},
            },
        }
        decision = build_next_action(task)
        self.assertEqual(decision["status"], "REPAIR_REQUIRED")
        self.assertEqual(decision["repair_assignments"][0]["engineer"], "Backend Engineer")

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
                              "exit_code": 0, "passed": 12, "failed": 0, "errors": 0}]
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

import Brain as workflow
class FastWorkflowTests(unittest.TestCase):
    @patch("Brain.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("Brain.analyze_task", return_value={"task": {"task_id": "test-1"}})
    def test_development_returns_fast_parallel_contract(self, _task_analysis, _cleanup):
        result = workflow.prepare_workflow("Build a small feature")

        self.assertEqual(result["mode"], "DEVELOPMENT")
        self.assertEqual(result["status"], "EXECUTION_CONTRACT_READY")
        contract = result["execution_contract"]
        self.assertEqual(contract["profile"], "FULL_TEAM_INDEPENDENT_PARALLEL")
        self.assertIn("Activate all 25 roles", contract["engineer_selection"])
        self.assertTrue(any("parallel" in rule.lower() for rule in contract["execution_rules"]))
        self.assertTrue(any("execution_dependencies" in rule for rule in contract["execution_rules"]))
        self.assertTrue(any("READY_TO_START" in rule for rule in contract["execution_rules"]))
        self.assertTrue(any("prerequisite" in rule.lower() for rule in contract["execution_rules"]))
        self.assertTrue(any("QA Automation Engineer" in rule and "QA Testing Engineer" in rule
                            for rule in contract["execution_rules"]))
        self.assertIn("not proof", contract["execution_claim"])
        self.assertTrue(any("exclusive domain ownership" in rule.lower() for rule in contract["execution_rules"]))
        self.assertTrue(any("domain_scope" in rule for rule in contract["execution_rules"]))

    @patch("Brain.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("Brain.evaluate_readiness_from_file",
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
        self.assertTrue(any("unchanged failing action" in rule.lower() for rule in recovery["policy"]))
        self.assertTrue(any("Never claim READY" in rule for rule in recovery["policy"]))

    @patch("Brain.run_due_cleanup", return_value={"status": "SKIPPED"})
    @patch("Brain.evaluate_readiness_from_file",
           return_value={"status": "READY_FOR_DEVELOPMENT", "development_ready": True})
    def test_follow_agents_keeps_readiness_only_when_ready(self, _readiness, _cleanup):
        result = workflow.prepare_workflow("Follow AGENTS.md")

        self.assertEqual(result["mode"], "READINESS_ONLY")
        self.assertTrue(result["development_ready"])
        self.assertIn("recovery_contract", result)


    def test_follow_agents_returns_executable_sequence_for_connected_agent(self):
        with patch.object(workflow, "run_due_cleanup", return_value={"status": "SKIPPED"}), patch.object(
            workflow, "evaluate_readiness_from_file",
            return_value={
                "status": "VERIFICATION_INCOMPLETE", "development_ready": False,
                "engineer_profiles": {"missing_or_failed": ["Architecture Engineer"]},
                "runtime_checks": {"missing_or_failed": ["qa_testing"]},
            },
        ), patch.object(workflow, "load_readiness_evidence", return_value={}):
            result = workflow.prepare_workflow("Follow AGENTS.md")
        directive = result["execution_directive"]
        self.assertTrue(directive["automatic_execution_required"])
        self.assertEqual(directive["protected_files"], ["AGENTS.md"])
        self.assertEqual(directive["roles_to_process_now"], ["Architecture Engineer"])
        self.assertEqual(directive["runtime_checks_to_process_now"], ["qa_testing"])
        self.assertEqual(len(directive["engineer_roster"]), 25)
        self.assertIn("dispatch", result)
        self.assertEqual(result["dispatch"]["operation"], "VERIFY_LIVE_MCP_CONNECTION")
        self.assertIn("Do not create or execute a product development task", directive["must_not"][0])
        self.assertIn("simultaneously", directive["sequence"][2]["action"])
        self.assertEqual(directive["engineer_activation_mode"], "PARALLEL")
        self.assertIn("read-only inspection", directive["sequence"][2]["action"])
        self.assertIn("structured plan", directive["sequence"][1]["action"].lower())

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
import Brain as learning_manager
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
            learning_manager.record_learning_manager_lesson(
                "T-1", "signature", "lesson", ["log"], {"status": "FAIL", "checks": []}
            )

    def test_verified_lesson_is_persisted(self):
        result = learning_manager.record_learning_manager_lesson(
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
                        "passed": 12, "failed": 0, "errors": 0}],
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
import Brain as lifecycle_manager
import Brain as qa_manager
import Brain as report_manager
import Brain as readiness_manager
import Brain as workflow
from Brain import may_remove_tool, record_tool_usage, unused_tool_candidates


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
            engine_root = base / "Intelligent Agent" / "Brain"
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
            {"task_id": "IS-TEST", "prompt": "Test task",
             "activated_engineers": list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES),
             "activities": (
                 [{"stage": "activation", "actor": role, "status": "PASS", "evidence": "Role activated and ready"}
                  for role in list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES)]
                 + [{"stage": "assessment", "actor": role, "status": "PASS", "evidence": __import__("json").dumps({"decision": "APPLICABLE", "findings": ["reviewed"], "risks": [], "missing_requirements": [], "improvement_proposals": [], "technical_plan": ["Review and plan domain-owned work"], "execution_dependencies": [], "planned_files": []})}
                    for role in list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES)]
             ),
             "acceptance_criteria": [{"status": "PASS", "evidence": "Acceptance criteria verified"}],
             "governance_gate": {"status": "PASS"}},
            {"status": "PASS"}, qa, [{"evidence": "checks passed"}],
        )
        self.assertEqual(report["status"], "COMPLETED")
        self.assertIn("# Task Final Report", report["markdown"])
        self.assertIn("| Section | Details |", report["markdown"])
        self.assertIn("Engineer Activation (25/25)", report["markdown"])
        self.assertFalse(report["suggestions"]["valid"])
        complete_report = report_manager.build_final_report(
            {"task_id": "IS-TEST-2", "prompt": "Test task", "suggestions": [f"Suggestion {i}" for i in range(7)],
             "activated_engineers": list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES),
             "activities": [{"stage": "assessment", "actor": role, "status": "PASS", "evidence": __import__("json").dumps({"decision": "APPLICABLE", "findings": ["reviewed"], "risks": [], "missing_requirements": [], "improvement_proposals": [], "technical_plan": ["Review and plan domain-owned work"]})} for role in list(Brain.DOMAIN_ENGINEERS + Brain.QA_ROLES)]},
            {"status": "PASS"}, qa, [],
        )
        self.assertTrue(complete_report["suggestions"]["valid"])


class ReadinessGateTests(unittest.TestCase):
    def _complete_session(self):
        return {
            "local_audit": {"status": "PASS", "checked_at": "2026-12-16T10:01:00+00:00",
                            "engineer_profiles_present": len(readiness_manager.ENGINEER_NAMES), "failures": []},
            "agent_connection": {"status": "PASS", "client_name": "Kilo Code",
                                 "verified_at": "2026-12-16T10:00:00+00:00"},
            "engineer_checks": {
                role: {"status": "PASS", "recorded_at": "2026-12-16T10:02:00+00:00",
                    "evidence": __import__("json").dumps({"role": role, "result": "PASS",
                        "execution_id": f"verify-{index}", "activation_status": "ACTIVATED",
                        "inspection": {"domain": role, "inspected_paths": ["."], "existing_assets": [],
                                       "missing_items": [f"No existing {role} implementation found"]},
                        "findings": [f"{role}: no existing domain implementation found; recorded as an inspection finding."],
                        "actions": ["load role instructions", "activate role", "inspect assigned domain read-only", "report findings and no project changes"],
                        "checks": [{"name": "profile_read", "result": "PASS", "evidence": "Instruction file loaded"},
                                   {"name": "activation", "result": "PASS", "evidence": "Role-specific activation response received"},
                                   {"name": "domain_inspection", "result": "PASS", "evidence": "Read-only domain inventory recorded"},
                                   {"name": "findings_reported", "result": "PASS", "evidence": "Existing and missing domain assets reported"},
                                   {"name": "no_project_changes", "result": "PASS", "evidence": "Workspace status unchanged"}],
                        "mode": "READINESS_ONLY", "development_work_performed": False})}
                for index, role in enumerate(readiness_manager.ENGINEER_NAMES)
            },
            "runtime_checks": {
                name: {
                    "status": "NOT_APPLICABLE" if name in {"qa_testing", "desktop_application_launch_and_gui_smoke_test"} else "PASS",
                    "evidence": __import__("json").dumps(
                        {"commands": [{"command": "python -m unittest discover", "working_directory": ".",
                                       "exit_code": 0, "passed": 3, "failed": 0, "errors": 0}],
                         "project_inventory": {"inspected": True, "project_empty": True,
                             "evidence": "Read-only inventory found no product source/build assets."}}
                        if name == "qa_automation" else
                        {"not_applicable": True, "discovery_evidence": "No prebuilt EXE/application artifacts found",
                         "runnable_targets_found": 0, "prebuilt_artifacts": [],
                         "build_definitions_inventory": [], "build_commands_executed": []}
                        if name == "qa_testing" else
                        {"not_applicable": True, "discovery_evidence": "No launchable desktop application found",
                         "launchable_application_found": False}
                        if name == "desktop_application_launch_and_gui_smoke_test" else
                        {"verification_plan_generated": True, "mode": "READINESS_ONLY",
                         "development_task_created": False, "product_source_files_modified": [],
                         "verification_plan": {"checks": ["MCP", "Engine", "Engineers", "Tools", "QA"],
                             "owners": ["Intelligent Agent", "Brain", "QA Engineers"],
                             "evidence_requirements": ["live tool response", "test output", "activation evidence"],
                             "repair_retest_order": ["diagnose", "framework repair", "retest"]}}
                        if name == "brain_plan_generation_no_execution" else
                        {"discovery_completed": True, "required_tools": [], "installation_results": [],
                         "tool_verification_results": [], "cleanup_audit_completed": True,
                         "cleanup_safety_review_completed": True, "cleanup_candidates": []}
                        if name == "tool_manager_installation_and_cleanup" else
                        {"fault_injected": True, "failure_detected": True, "root_cause_identified": True,
                         "repair_applied": True, "retest_passed": True, "repair_scope": "Intelligent Agent/Tests/fixtures",
                         "product_source_files_modified": [], "diagnosis_evidence": "Controlled fault identified",
                         "repair_evidence": "Fixture-only repair applied", "retest_evidence": "Fixture retest passed"}
                        if name == "framework_failure_diagnosis_and_repair" else
                        {"action": f"Executed {name}", "result": "PASS", "evidence": f"Captured result for {name}"}
                    ),
                    "recorded_at": "2026-12-16T10:03:00+00:00",
                }
                for name in readiness_manager.REQUIRED_RUNTIME_CHECKS
            },
        }

    def test_ready_requires_all_25_individual_activations_and_verification_only_gates(self):
        session = self._complete_session()
        session["runtime_checks"]["desktop_application_launch_and_gui_smoke_test"] = {
            "status": "NOT_APPLICABLE",
            "evidence": __import__("json").dumps({"not_applicable": True,
                "discovery_evidence": "No launchable desktop application found in the inspected project.",
                "launchable_application_found": False}),
            "recorded_at": "2026-12-16T10:03:00+00:00"
        }
        result = readiness_manager.evaluate_readiness(session)
        self.assertTrue(result["development_ready"])
        self.assertEqual(result["engineer_profiles"]["present"], 25)
        self.assertEqual(result["engineer_profiles"]["activated_and_responded"], 25)
        self.assertEqual(result["engineer_profiles"]["activation_policy"],
                         "Initial Follow AGENTS.md readiness broadcasts activation to all 25 Engineers simultaneously. Each independently records ACTIVATED, a read-only domain inspection and findings; no READY/NOT_READY or APPLICABLE/NOT_APPLICABLE readiness labels are used. Normal development separately collects all 25 task assessments and requires the validated 25/25 gate before implementation.")

    def test_missing_individual_engineer_activation_blocks_readiness(self):
        session = self._complete_session()
        del session["engineer_checks"]["Robotics Engineer"]
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Robotics Engineer", result["engineer_profiles"]["missing_or_failed"])

    def test_engineer_activation_requires_inspection_and_findings_not_applicability_statuses(self):
        session = self._complete_session()
        import json
        item = session["engineer_checks"]["Backend Engineer"]
        evidence = json.loads(item["evidence"])
        evidence["checks"] = [check for check in evidence["checks"] if check["name"] != "domain_inspection"]
        item["evidence"] = json.dumps(evidence)
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Backend Engineer", result["engineer_profiles"]["missing_or_failed"])

    def test_qa_testing_launches_every_existing_exe_without_building(self):
        import json
        session = self._complete_session()
        evidence = {
            "discovery_evidence": "Read-only inventory found two prebuilt EXE files.",
            "runnable_targets_found": 2,
            "prebuilt_artifacts": ["bin/AppA.exe", "bin/AppB.exe"],
            "build_definitions_inventory": ["CMakeLists.txt"],
            "build_commands_executed": [],
            "launch_results": [
                {"artifact_path": "bin/AppA.exe", "attempted": True, "result": "PASS", "pid": 1201,
                 "interactions": [{"action": "Open main window", "result": "PASS", "evidence": "Window rendered"}]},
                {"artifact_path": "bin/AppB.exe", "attempted": True, "result": "PASS", "pid": 1202,
                 "interactions": [{"action": "Open main window", "result": "PASS", "evidence": "Window rendered"}]},
            ],
        }
        session["runtime_checks"]["qa_testing"] = {
            "status": "PASS", "recorded_at": "2026-12-16T10:03:00+00:00",
            "evidence": json.dumps(evidence),
        }
        result = readiness_manager.evaluate_readiness(session)
        self.assertTrue(result["development_ready"])

    def test_engineer_activation_must_be_readiness_only_and_not_development(self):
        session = self._complete_session()
        import json
        item = session["engineer_checks"]["Backend Engineer"]
        evidence = json.loads(item["evidence"])
        evidence["development_work_performed"] = True
        item["evidence"] = json.dumps(evidence)
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("Backend Engineer", result["engineer_profiles"]["missing_or_failed"])

    def test_qa_testing_not_applicable_is_accepted_only_with_empty_target_evidence(self):
        session = self._complete_session()
        session["runtime_checks"]["qa_testing"] = {
            "status": "NOT_APPLICABLE", "recorded_at": "2026-12-16T10:03:00+00:00",
            "evidence": __import__("json").dumps({"not_applicable": True,
                "discovery_evidence": "Inspected project root and found no prebuilt EXE/application artifacts.",
                "runnable_targets_found": 0, "prebuilt_artifacts": [],
                "build_definitions_inventory": [], "build_commands_executed": []})}
        result = readiness_manager.evaluate_readiness(session)
        self.assertTrue(result["development_ready"])

    def test_qa_testing_not_applicable_without_discovery_evidence_blocks(self):
        session = self._complete_session()
        session["runtime_checks"]["qa_testing"] = {
            "status": "NOT_APPLICABLE", "recorded_at": "2026-12-16T10:03:00+00:00",
            "evidence": __import__("json").dumps({"not_applicable": True,
                "discovery_evidence": "", "runnable_targets_found": 0, "prebuilt_artifacts": [],
                "build_definitions_inventory": [], "build_commands_executed": []})}
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])

    def test_missing_engineer_profile_blocks_readiness(self):
        session = self._complete_session()
        session["local_audit"]["engineer_profiles_present"] = 24
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertEqual(result["engineer_profiles"]["present"], 24)

    def test_stale_runtime_evidence_blocks_readiness(self):
        session = self._complete_session()
        session["runtime_checks"]["tool_discovery_and_invocation"]["recorded_at"] = "2026-12-16T09:59:00+00:00"
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("tool_discovery_and_invocation", result["runtime_checks"]["missing_or_failed"])

    def test_missing_runtime_evidence_blocks_readiness(self):
        session = self._complete_session()
        del session["runtime_checks"]["verification_state_persistence"]
        result = readiness_manager.evaluate_readiness(session)
        self.assertFalse(result["development_ready"])
        self.assertIn("verification_state_persistence", result["runtime_checks"]["missing_or_failed"])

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

class ReadinessDispatcherTests(unittest.TestCase):
    def test_dispatcher_requires_fresh_mcp_connection_first(self):
        result = Brain.dispatch_next_readiness_action(
            readiness={"local_audit_status": "NOT_RUN", "engineer_profiles": {"missing_or_failed": []},
                       "runtime_checks": {"missing_or_failed": []}, "development_ready": False},
            session={"agent_connection": None},
        )
        self.assertEqual(result["operation"], "VERIFY_LIVE_MCP_CONNECTION")
        self.assertEqual(result["mcp_calls"][0]["tool"], "verify_agent_connection")

    def test_dispatcher_generates_plan_before_engineer_activation(self):
        result = Brain.dispatch_next_readiness_action(
            readiness={"local_audit_status": "PASS", "engineer_profiles": {"missing_or_failed": ["Architecture Engineer"]},
                       "runtime_checks": {"missing_or_failed": ["brain_plan_generation_no_execution"]},
                       "development_ready": False},
            session={"agent_connection": {"verified_at": "2026-12-20T00:00:00+00:00"},
                     "local_audit": {"status": "PASS"}, "runtime_checks": {}, "engineer_checks": {}},
        )
        self.assertEqual(result["operation"], "GENERATE_AND_RECORD_READINESS_PLAN")

    def test_dispatcher_activates_all_missing_engineers_in_parallel(self):
        result = Brain.dispatch_next_readiness_action(
            readiness={"local_audit_status": "PASS", "engineer_profiles": {"missing_or_failed": ["Architecture Engineer", "UI-UX Engineer"]},
                       "runtime_checks": {"missing_or_failed": []}, "development_ready": False},
            session={"agent_connection": {"verified_at": "2026-12-20T00:00:00+00:00"},
                     "local_audit": {"status": "PASS"}, "runtime_checks": {}, "engineer_checks": {}},
        )
        self.assertEqual(result["operation"], "ACTIVATE_AND_INSPECT_ALL_25_ENGINEERS_IN_PARALLEL_READ_ONLY")
        self.assertEqual(result["dispatch_mode"], "PARALLEL")
        self.assertEqual(result["engineers_to_activate"], ["Architecture Engineer", "UI-UX Engineer"])
        self.assertEqual(len(result["parallel_mcp_requests"]), 2)
        self.assertTrue(all(item["tool"] == "get_engineer_instructions" for item in result["parallel_mcp_requests"]))

    def test_dispatcher_routes_failed_runtime_check_to_recovery(self):
        result = Brain.dispatch_next_readiness_action(
            readiness={"local_audit_status": "PASS", "engineer_profiles": {"missing_or_failed": []},
                       "runtime_checks": {"missing_or_failed": ["qa_automation"]}, "development_ready": False},
            session={"agent_connection": {"verified_at": "2026-12-20T00:00:00+00:00"},
                     "local_audit": {"status": "PASS"},
                     "runtime_checks": {"qa_automation": {"status": "FAIL", "evidence": "pytest exit 1"}},
                     "engineer_checks": {}},
        )
        self.assertEqual(result["state"], "RECOVERY_REQUIRED")
        self.assertIn("QA targeted and regression retest", result["required_sequence"])


    def test_operational_connection_and_activation_failures_are_brain_owned(self):
        for area in ("connection", "engineer_activation", "evidence_schema", "dispatcher"):
            result = Brain.classify_issue(None, area)
            self.assertEqual(result["owner_type"], "INTELLIGENT_AGENT_OPERATIONAL")
            self.assertEqual(result["repair_owner"], "Intelligent Brain")
            self.assertEqual(result["execution_actor"], "Connected IDE AI Agent")

    def test_product_domain_defect_stays_with_owning_engineer(self):
        result = Brain.classify_issue("Backend Engineer", "application_code")
        self.assertEqual(result["owner_type"], "DOMAIN_ENGINEER")
        self.assertEqual(result["repair_owner"], "Backend Engineer")

    def test_dispatcher_never_returns_complete_when_development_ready_is_false(self):
        result = Brain.dispatch_next_readiness_action(
            readiness={"status": "VERIFICATION_INCOMPLETE", "local_audit_status": "PASS",
                       "engineer_profiles": {"missing_or_failed": []},
                       "runtime_checks": {"missing_or_failed": []}, "development_ready": False},
            session={"agent_connection": {"verified_at": "2026-12-20T00:00:00+00:00"},
                     "local_audit": {"status": "PASS"}, "runtime_checks": {}, "engineer_checks": {}},
        )
        self.assertEqual(result["state"], "RECOVERY_REQUIRED")
        self.assertEqual(result["operation"], "DIAGNOSE_UNRESOLVED_READINESS_GATE")
        self.assertNotEqual(result["state"], "COMPLETE")





    def test_failed_plan_evidence_enters_recovery_before_engineer_activation(self):
        result = Brain.dispatch_next_readiness_action(
            readiness={"local_audit_status": "PASS",
                       "engineer_profiles": {"missing_or_failed": ["Architecture Engineer"]},
                       "runtime_checks": {"missing_or_failed": ["brain_plan_generation_no_execution"]},
                       "development_ready": False},
            session={"agent_connection": {"verified_at": "2026-12-20T00:00:00+00:00"},
                     "local_audit": {"status": "PASS"},
                     "runtime_checks": {"brain_plan_generation_no_execution": {
                         "status": "FAIL", "evidence": "readiness plan command failed"}},
                     "engineer_checks": {}},
        )
        self.assertEqual(result["state"], "RECOVERY_REQUIRED")
        self.assertEqual(result["failed_check"], "brain_plan_generation_no_execution")


class AutonomousRecoveryControllerTests(unittest.TestCase):
    def test_failed_runtime_records_trigger_recovery(self):
        for status in ("FAIL", "BLOCKED", "ERROR"):
            with self.subTest(status=status):
                required, reason = Brain._readiness_record_requires_recovery(
                    "qa_automation", {"status": status, "evidence": "captured failure"}
                )
                self.assertTrue(required)
                self.assertIn(status, reason)

    def test_brain_rejected_pass_record_triggers_recovery_not_reexecution(self):
        required, reason = Brain._readiness_record_requires_recovery(
            "qa_automation", {"status": "PASS", "evidence": "{malformed or stale evidence}"}
        )
        self.assertTrue(required)
        self.assertIn("Brain rejected", reason)

    def test_unrecorded_runtime_check_is_not_misclassified_as_recovery(self):
        required, reason = Brain._readiness_record_requires_recovery("qa_automation", None)
        self.assertFalse(required)
        self.assertEqual(reason, "")

    def test_not_applicable_is_rejected_for_mandatory_framework_check(self):
        required, reason = Brain._readiness_record_requires_recovery(
            "qa_automation", {"status": "NOT_APPLICABLE", "evidence": "no tests"}
        )
        self.assertTrue(required)
        self.assertIn("not permitted", reason)

    def test_recovery_contract_has_no_fixed_retry_limit_and_requires_new_strategy(self):
        contract = Brain._readiness_recovery_contract()
        policy = contract["retry_policy"]
        self.assertEqual(policy["mode"], "UNBOUNDED_EVIDENCE_DRIVEN_RECOVERY")
        self.assertIsNone(policy["fixed_retry_limit"])
        self.assertIn("materially revised", policy["required_before_retry"])
        self.assertIn("fresh_Brain_reaudit", policy["required_cycle"])
        self.assertTrue(policy["continuation_rule"])
        self.assertEqual(policy["terminal_states"], ["COMPLETE", "HARD_BLOCKED"])

    def test_recovery_history_counts_attempts_and_detects_no_progress(self):
        session = {
            "runtime_check_attempts": {"qa_automation": 4},
            "runtime_check_history": {"qa_automation": [
                {"status": "FAIL", "evidence": "same traceback"},
                {"status": "FAIL", "evidence": "same traceback"},
                {"status": "FAIL", "evidence": "same traceback"},
            ]},
        }
        history = Brain._readiness_recovery_history(session, "qa_automation")
        self.assertEqual(history["total_attempts"], 4)
        self.assertEqual(history["retained_attempts"], 3)
        self.assertTrue(history["no_progress_detected"])
        self.assertIn("materially different strategy", history["required_response"])

    def test_recovery_history_does_not_flag_distinct_attempts_as_no_progress(self):
        session = {
            "runtime_check_attempts": {"qa_automation": 3},
            "runtime_check_history": {"qa_automation": [
                {"status": "FAIL", "evidence": "first traceback"},
                {"status": "FAIL", "evidence": "second traceback"},
                {"status": "FAIL", "evidence": "third traceback"},
            ]},
        }
        history = Brain._readiness_recovery_history(session, "qa_automation")
        self.assertFalse(history["no_progress_detected"])


    def test_hard_blocker_requires_complete_structured_intervention_evidence(self):
        import json
        record = {"status": "BLOCKED", "evidence": json.dumps({
            "hard_blocker": True,
            "blocker_type": "PERMISSION",
            "evidence": "Host denied the required operation",
            "intervention_required": "Administrator must grant the permission",
            "resume_condition": "Permission is granted and MCP reconnects",
        })}
        blocker = Brain._verified_readiness_hard_blocker(record)
        self.assertIsNotNone(blocker)
        self.assertEqual(blocker["blocker_type"], "PERMISSION")

    def test_unstructured_blocked_record_remains_recoverable(self):
        blocker = Brain._verified_readiness_hard_blocker({
            "status": "BLOCKED", "evidence": "Permission denied"
        })
        self.assertIsNone(blocker)

class VerifiedLessonLearningTests(unittest.TestCase):
    def test_only_fully_verified_lessons_are_persisted(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "VerifiedLessons.json"
            lesson = Brain.record_verified_lesson(
                "A verified recovery insight",
                scope="Intelligent Brain dispatcher",
                evidence=["before/after test output", "QA retest output"],
                focused_tests="PASS",
                regression_tests="PASS",
                independent_qa="PASS",
                brain_audit="PASS",
                path=target,
            )
            stored = Brain.load_verified_lessons(target)
            self.assertEqual(len(stored), 1)
            self.assertEqual(stored[0]["lesson_id"], lesson["lesson_id"])
            self.assertEqual(stored[0]["reuse_policy"], "REVALIDATE_AGAINST_CURRENT_PROJECT_BEFORE_USE")

    def test_unverified_lesson_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "VerifiedLessons.json"
            with self.assertRaises(PermissionError):
                Brain.record_verified_lesson(
                    "Unverified insight",
                    scope="Brain",
                    evidence=["test failed"],
                    focused_tests="FAIL",
                    regression_tests="PASS",
                    independent_qa="PASS",
                    brain_audit="PASS",
                    path=target,
                )
            self.assertEqual(Brain.load_verified_lessons(target), [])


if __name__ == '__main__':
    unittest.main()
