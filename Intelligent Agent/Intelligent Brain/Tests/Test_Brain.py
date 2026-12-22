import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "brain_under_test", Path(__file__).resolve().parents[1] / "Runtime" / "Brain.py"
)
brain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(brain)


def proof(label):
    return {
        "summary": label,
        "commands": ["python -m unittest"],
        "exit_code": 0,
        "checks": [{"name": label + " checks", "status": "PASS"}],
        "artifacts": ["artifacts/" + label.replace(" ", "_") + ".log"],
    }


def failure_proof(label):
    return {
        "summary": label,
        "commands": ["python -m unittest"],
        "exit_code": 1,
        "checks": [{"name": label + " checks", "status": "FAIL"}],
        "artifacts": ["artifacts/" + label.replace(" ", "_") + ".log"],
    }

def manual_qa_proof(label, desktop_target=None):
    evidence = proof(label)
    details = {
        "application_discovery": {
            "complete": True,
            "targets": ([{"kind": "desktop_app", "path": desktop_target}] if desktop_target else [{"kind": "api", "path": "Backend/api.py"}]),
            "searched_paths": ["workspace/**"],
        },
        "qa_assessment": {
            "decision": "APPLICABLE",
            "reason": "A relevant testable project target exists."
        }
    }
    if desktop_target:
        evidence["commands"].append(desktop_target)
        details["application_launch"] = {
            "status": "PASS",
            "target_path": desktop_target,
            "command": desktop_target,
            "artifacts": ["artifacts/application-launch.log"],
            "manual_checks": [
                {"name": "Application startup", "status": "PASS"},
                {"name": "Main UI interaction", "status": "PASS"},
            ],
        }
    evidence["details"] = details
    return evidence



def plan(files, dependencies=None):
    return {
        "planned_files": files,
        "execution_dependencies": dependencies or [],
    }


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        brain.RUNTIME_DIR = root / "Runtime"
        brain.DB_PATH = brain.RUNTIME_DIR / "test.sqlite3"
        brain.TOOLS_DIR = root / "Tools"
        brain.TOOLS_REGISTRY = brain.TOOLS_DIR / "Registry.json"
        brain.TEAM_DIR = root / "Engineer Team"
        brain.TEAM_DIR.mkdir(parents=True)
        for name in brain.ENGINEERS:
            (brain.TEAM_DIR / brain.FOLDER_MAP.get(name, name)).mkdir()
        self.task_id = brain.start("Backend API task")["task_id"]

    def tearDown(self):
        self.tmp.cleanup()

    def assess_all(self, applicable=("Backend Engineer",), review=(brain.QA_AUTO, brain.QA_TEST), plans=None):
        plans = plans or {"Backend Engineer": plan(["Backend/api.py"])}
        result = None
        for name in brain.ENGINEERS:
            if name in applicable:
                result = brain.assessment(
                    self.task_id, name, "APPLICABLE", "Domain implementation required",
                    "Implement the domain deliverable", technical_plan=plans.get(name)
                )
            elif name in review:
                result = brain.assessment(
                    self.task_id, name, "REVIEW_ONLY", "Review this task from QA perspective",
                    "Assess QA scope"
                )
            else:
                result = brain.assessment(
                    self.task_id, name, "NOT_APPLICABLE", "No work in this domain"
                )
        return result

    def test_exact_25_gate_blocks_early_clearance_and_implementation(self):
        for name in brain.ENGINEERS[:-1]:
            brain.assessment(self.task_id, name, "NOT_APPLICABLE", "Outside domain")
        with self.assertRaises(ValueError):
            brain.authorize_deliverable(self.task_id, "Backend Engineer")
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))

    def test_duplicate_assessment_rejected(self):
        brain.assessment(self.task_id, "Backend Engineer", "APPLICABLE",
                         "Backend task", "API", technical_plan=plan(["Backend/api.py"]))
        with self.assertRaises(ValueError):
            brain.assessment(self.task_id, "Backend Engineer", "APPLICABLE",
                             "Again", "API", technical_plan=plan(["Backend/api.py"]))

    def test_applicable_requires_engineer_owned_plan(self):
        with self.assertRaises(ValueError):
            brain.assessment(self.task_id, "Backend Engineer", "APPLICABLE", "Backend task", "API")

    def test_implementation_requires_ready_to_start_clearance(self):
        self.assess_all()
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))

    def test_full_workflow_and_sequential_independent_qa(self):
        result = self.assess_all()
        self.assertEqual(result["assessment_count"], 25)
        self.assertEqual(result["status"], "IMPLEMENTATION_READY")
        self.assertEqual(result["implementation_dispatch"], ["Backend Engineer"])
        self.assertEqual(brain.authorize_deliverable(self.task_id, "Backend Engineer")["status"], "READY_TO_START")
        result = brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        self.assertEqual(result["status"], "QA_AUTOMATION_PENDING")
        with self.assertRaises(ValueError):
            brain.qa_result(self.task_id, brain.QA_TEST, "PASS", manual_qa_proof("testing"))
        result = brain.qa_result(self.task_id, brain.QA_AUTO, "PASS", proof("automation"))
        self.assertEqual(result["status"], "QA_TESTING_PENDING")
        result = brain.qa_result(self.task_id, brain.QA_TEST, "PASS", manual_qa_proof("independent testing", "dist/OmniXXCore.exe"))
        self.assertEqual(result["status"], "TASK_PASS")

    def test_qa_testing_rejects_desktop_exe_pass_without_manual_launch(self):
        evidence = manual_qa_proof("desktop QA")
        evidence["details"]["application_discovery"]["targets"] = [
            {"kind": "desktop_app", "path": "dist/OmniXXCore.exe"}
        ]
        with self.assertRaises(ValueError):
            brain.qa_result(self.task_id, brain.QA_TEST, "PASS", evidence)

    def test_qa_testing_accepts_desktop_exe_only_with_manual_launch_evidence(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        brain.qa_result(self.task_id, brain.QA_AUTO, "PASS", proof("automation"))
        result = brain.qa_result(
            self.task_id, brain.QA_TEST, "PASS",
            manual_qa_proof("desktop application", "dist/OmniXXCore.exe")
        )
        self.assertEqual(result["status"], "TASK_PASS")

    def test_dependency_waits_then_receives_clearance(self):
        plans = {
            "Backend Engineer": plan(["Backend/api.py"]),
            "Database Engineer": plan(["Database/schema.sql"], ["Backend Engineer"]),
        }
        self.assess_all(applicable=("Backend Engineer", "Database Engineer"), plans=plans)
        result = brain.authorize_deliverable(self.task_id, "Database Engineer")
        self.assertEqual(result["status"], "WAITING_DEPENDENCY")
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        result = brain.authorize_deliverable(self.task_id, "Database Engineer")
        self.assertEqual(result["status"], "READY_TO_START")

    def test_independent_engineers_can_work_in_parallel_and_recover_independently(self):
        plans = {
            "Backend Engineer": plan(["Backend/api.py"]),
            "Frontend Engineer": plan(["Frontend/app.js"]),
        }
        self.assess_all(
            applicable=("Backend Engineer", "Frontend Engineer"),
            plans=plans
        )
        backend = brain.authorize_deliverable(self.task_id, "Backend Engineer")
        frontend = brain.authorize_deliverable(self.task_id, "Frontend Engineer")
        self.assertEqual(backend["status"], "READY_TO_START")
        self.assertEqual(frontend["status"], "READY_TO_START")

        failed = brain.engineer_result(
            self.task_id, "Backend Engineer", "FAIL",
            failure_proof("backend isolated failure")
        )
        self.assertEqual(failed["status"], "REPAIR_REQUIRED")
        self.assertEqual(failed["repair_owners"], ["Backend Engineer"])

        # An unrelated Engineer with an existing clearance can continue while
        # another Engineer has an open repair.
        progress = brain.engineer_result(
            self.task_id, "Frontend Engineer", "IN_PROGRESS",
            {"summary": "Frontend implementation continues independently."}
        )
        self.assertEqual(progress["status"], "REPAIR_REQUIRED")

        second_failure = brain.engineer_result(
            self.task_id, "Frontend Engineer", "FAIL",
            failure_proof("frontend independent failure")
        )
        self.assertEqual(
            second_failure["repair_owners"],
            ["Backend Engineer", "Frontend Engineer"]
        )

        backend_repaired = brain.engineer_result(
            self.task_id, "Backend Engineer", "PASS", proof("backend repaired")
        )
        self.assertEqual(backend_repaired["status"], "REPAIR_REQUIRED")
        self.assertEqual(backend_repaired["repair_owners"], ["Frontend Engineer"])

        frontend_repaired = brain.engineer_result(
            self.task_id, "Frontend Engineer", "PASS", proof("frontend repaired")
        )
        self.assertEqual(frontend_repaired["status"], "QA_AUTOMATION_PENDING")
        self.assertEqual(frontend_repaired["repair_owners"], [])
        self.assertEqual(
            brain.report(self.task_id)["report_data"]["repair_owners"], []
        )

    def test_overlapping_planned_files_rejected(self):
        plans = {
            "Backend Engineer": plan(["shared/config.json"]),
            "Database Engineer": plan(["shared/config.json"]),
        }
        self.assess_all(applicable=("Backend Engineer", "Database Engineer"), plans=plans)
        with self.assertRaises(ValueError):
            brain.authorize_deliverable(self.task_id, "Backend Engineer")

    def test_engineer_failure_is_accepted_routed_and_preserved_in_final_report(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        result = brain.engineer_result(
            self.task_id, "Backend Engineer", "FAIL", failure_proof("backend self-test failure")
        )
        self.assertEqual(result["status"], "REPAIR_REQUIRED")
        self.assertEqual(result["repair_owner"], "Backend Engineer")
        result = brain.engineer_result(
            self.task_id, "Backend Engineer", "PASS", proof("backend repair verified")
        )
        self.assertEqual(result["status"], "QA_AUTOMATION_PENDING")
        report = brain.report(self.task_id)["report_data"]
        self.assertTrue(any(x["source"] == "ENGINEER" for x in report["problem_evidence"]))
        self.assertTrue(any(x["source"] == "ENGINEER_REPAIR" for x in report["repair_evidence"]))

    def test_qa_failure_assigns_repair_and_resets_both_qa_gates(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        result = brain.qa_result(
            self.task_id, brain.QA_AUTO, "FAIL", failure_proof("automation failure"), "Backend Engineer"
        )
        self.assertEqual(result["status"], "REPAIR_REQUIRED")
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Frontend Engineer", "PASS", proof("wrong owner"))
        result = brain.engineer_result(
            self.task_id, "Backend Engineer", "PASS", proof("backend repaired")
        )
        self.assertEqual(result["status"], "QA_AUTOMATION_PENDING")
        state = brain.status(self.task_id)
        self.assertEqual(state["qa"][brain.QA_TEST]["status"], "PENDING")

    def test_qa_testing_failure_repairs_only_owner_then_reopens_both_qa_gates(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        brain.qa_result(self.task_id, brain.QA_AUTO, "PASS", proof("automation"))

        failed = brain.qa_result(
            self.task_id, brain.QA_TEST, "FAIL",
            failure_proof("live conversation flow failure"),
            "Backend Engineer"
        )
        self.assertEqual(failed["status"], "REPAIR_REQUIRED")
        self.assertEqual(failed["repair_owner"], "Backend Engineer")

        repaired = brain.engineer_result(
            self.task_id, "Backend Engineer", "PASS",
            proof("backend conversation flow repaired")
        )
        self.assertEqual(repaired["status"], "QA_AUTOMATION_PENDING")
        state = brain.status(self.task_id)
        self.assertEqual(state["qa"][brain.QA_AUTO]["status"], "PENDING")
        self.assertEqual(state["qa"][brain.QA_TEST]["status"], "PENDING")

        brain.qa_result(self.task_id, brain.QA_AUTO, "PASS", proof("automation retest"))
        completed = brain.qa_result(
            self.task_id, brain.QA_TEST, "PASS", manual_qa_proof("live conversation retest", "dist/OmniXXCore.exe")
        )
        self.assertEqual(completed["status"], "TASK_PASS")

    def test_qa_system_failure_routes_to_brain_and_reopens_qa_after_recovery(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        result = brain.qa_result(
            self.task_id, brain.QA_AUTO, "FAIL", failure_proof("mcp integration failure"),
            defect_scope="SYSTEM"
        )
        self.assertEqual(result["status"], "SYSTEM_RECOVERY_REQUIRED")
        self.assertEqual(result["repair_owner"], "Intelligent Brain")
        with self.assertRaises(ValueError):
            brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("wrong owner"))
        result = brain.system_recovery_result(
            self.task_id, "PASS", proof("system recovery verified")
        )
        self.assertEqual(result["status"], "QA_AUTOMATION_PENDING")
        self.assertIsNone(result["repair_owner"])
        state = brain.status(self.task_id)
        self.assertEqual(state["qa"][brain.QA_AUTO]["status"], "PENDING")
        self.assertEqual(state["qa"][brain.QA_TEST]["status"], "PENDING")

    def test_system_recovery_blocked_requires_proven_external_blocker(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        brain.qa_result(
            self.task_id, brain.QA_AUTO, "FAIL", failure_proof("system failure"),
            defect_scope="SYSTEM"
        )
        with self.assertRaises(ValueError):
            brain.system_recovery_result(
                self.task_id, "BLOCKED",
                {"summary": "MCP unavailable", "artifacts": ["evidence/mcp.log"]}
            )

    def test_qa_failure_requires_applicable_repair_owner(self):
        self.assess_all()
        brain.authorize_deliverable(self.task_id, "Backend Engineer")
        brain.engineer_result(self.task_id, "Backend Engineer", "PASS", proof("backend"))
        with self.assertRaises(ValueError):
            brain.qa_result(
                self.task_id, brain.QA_AUTO, "FAIL", proof("automation failure"), "Frontend Engineer"
            )

    def test_all_not_applicable_is_blocked(self):
        result = self.assess_all(applicable=(), review=())
        self.assertEqual(result["status"], "BLOCKED_NO_APPLICABLE_ENGINEER")
        self.assertEqual(result["implementation_dispatch"], [])

    def test_review_only_and_not_applicable_are_distinct(self):
        self.assess_all()
        state = brain.status(self.task_id)
        self.assertEqual(state["assessments"][brain.QA_AUTO]["decision"], "REVIEW_ONLY")
        self.assertEqual(state["assessments"]["Frontend Engineer"]["decision"], "NOT_APPLICABLE")

    def test_completion_report_is_structured_and_color_coded(self):
        self.assess_all()
        result = brain.report(self.task_id)
        colors = {row["item"]: row.get("color") for row in result["completion_table"]}
        self.assertEqual(colors["APPLICABLE"], "green")
        self.assertEqual(colors["REVIEW_ONLY"], "blue")
        self.assertEqual(colors["NOT_APPLICABLE"], "grey")
        self.assertEqual(result["status"], "IMPLEMENTATION_READY")
        self.assertEqual(len(result["report_data"]["engineer_summary"]), 25)
        self.assertIn("testing_summary", result["report_data"])
        self.assertIn("problem_evidence", result["report_data"])
        self.assertIn("reporting_contract", result["report_data"])


    def test_tool_request_returns_host_contract_and_records_verified_installation(self):
        result = brain.request_tool(
            "pytest-tool", "pytest", "8.3.5", "QA Automation Engineer",
            "Required to run the project's automated test suite."
        )
        self.assertEqual(result["status"], "AWAITING_HOST_INSTALL")
        self.assertFalse(result["brain_executed_installation"])
        contract = result["execution_contract"]
        self.assertEqual(contract["executor"], "Connected IDE AI Agent (Kilo Code)")
        self.assertIn(str(brain.TOOLS_DIR / "pytest-tool"), " ".join(contract["command"]))
        self.assertEqual(brain.tool_request_status(result["request_id"])["status"], "AWAITING_HOST_INSTALL")
        install_command = " ".join(contract["command"])
        invocation_command = "python -c 'import pytest; print(pytest.__version__)'"

        evidence = {
            "summary": "Kilo Code installed and invoked pytest successfully.",
            "commands": [install_command, invocation_command],
            "exit_code": 0,
            "artifacts": ["Intelligent Agent/Tools/pytest-tool/intelligent-tool.json",
                          "Intelligent Agent/Tools/pytest-tool/install-verification.log"],
            "details": {
                "installed_path": "Intelligent Agent/Tools/pytest-tool",
                "package_version": "8.3.5",
                "invocation": {
                    "status": "PASS",
                    "command": invocation_command,
                    "result": "8.3.5"
                }
            }
        }
        installed = brain.submit_tool_install_result(result["request_id"], "INSTALLED", evidence)
        self.assertEqual(installed["status"], "INSTALLED")
        self.assertEqual(brain.tool_registry()["tools"][0]["package"], "pytest")
        self.assertEqual(brain.tool_registry()["tools"][0]["installer"], "Connected IDE AI Agent")
        self.assertEqual(brain.tool_request_status(result["request_id"])["status"], "INSTALLED")

    def test_matching_verified_tool_is_reused_instead_of_installed_twice(self):
        first = brain.request_tool(
            "pytest-tool", "pytest", "8.3.5", "QA Automation Engineer", "Need pytest"
        )
        invocation_command = "python -c \"import pytest; print(pytest.__version__)\""
        install_command = " ".join(first["execution_contract"]["command"])
        evidence = {
            "summary": "Installed and invoked pytest.",
            "commands": [install_command, invocation_command],
            "exit_code": 0,
            "artifacts": ["Intelligent Agent/Tools/pytest-tool/intelligent-tool.json",
                          "Intelligent Agent/Tools/pytest-tool/install.log"],
            "details": {
                "installed_path": "Intelligent Agent/Tools/pytest-tool",
                "package_version": "8.3.5",
                "invocation": {"status": "PASS", "command": invocation_command, "result": "8.3.5"}
            }
        }
        brain.submit_tool_install_result(first["request_id"], "INSTALLED", evidence)
        reused = brain.request_tool(
            "pytest-copy", "pytest", "8.3.5", "QA Testing Engineer", "Same package already required"
        )
        self.assertEqual(reused["status"], "AVAILABLE")
        self.assertEqual(reused["tool"]["tool_id"], "pytest-tool")

    def test_tool_install_result_rejects_outside_shared_tools_path(self):
        result = brain.request_tool(
            "pytest-tool", "pytest", "8.3.5", "QA Automation Engineer", "Need pytest"
        )
        evidence = {
            "summary": "Installed outside shared tools.",
            "commands": ["python -m pip install pytest==8.3.5"],
            "exit_code": 0,
            "artifacts": ["install.log"],
            "details": {
                "installed_path": "Somewhere/else",
                "package_version": "8.3.5",
                "invocation": {"status": "PASS", "command": "pytest --version", "result": "pytest 8.3.5"}
            }
        }
        with self.assertRaises(ValueError):
            brain.submit_tool_install_result(result["request_id"], "INSTALLED", evidence)

    def test_tool_request_requires_pinned_version_and_authorized_requester(self):
        with self.assertRaises(ValueError):
            brain.request_tool("pytest-tool", "pytest", "", "QA Automation Engineer", "Need tests")
        with self.assertRaises(ValueError):
            brain.request_tool("pytest-tool", "pytest", "8.3.5", "Unknown Agent", "Need tests")

    def test_readiness_dispatcher_requires_real_checks_and_25_engineer_reports(self):
        plan_result = brain.readiness_plan()
        self.assertEqual(plan_result["mode"], "READINESS_ONLY")
        self.assertEqual(plan_result["execution_mode"], "PLAN_ONLY")
        self.assertFalse(plan_result["safety"]["development_task_created"])
        self.assertEqual(len(plan_result["checks"]), 14)

        check_ids = [check["id"] for check in plan_result["checks"]]
        self.assertNotIn("brain_plan_generation_no_execution", check_ids)
        first_wave = brain.readiness_next()
        self.assertEqual(first_wave["dispatch_mode"], "PARALLEL_WAVE")
        self.assertEqual([item["check_id"] for item in first_wave["actions"]], ["mcp_live_connection"])
        with self.assertRaises(ValueError):
            brain.record_runtime_check(
                "mcp_live_connection", "PASS",
                {"summary": "No artifact supplied", "artifacts": []}
            )

        for check in brain.READINESS_CHECKS:
            evidence = {
                "summary": "Observed " + check["id"],
                "artifacts": ["evidence/" + check["id"] + ".log"],
                "details": {"observed": True},
            }
            if check["id"] == "brain_runtime":
                evidence["commands"] = ["python -m compileall", "Brain API smoke checks"]
                evidence["exit_code"] = 0
                evidence["checks"] = [{"name": "Brain runtime checks", "status": "PASS"}]
                evidence["details"]["verification_checks"] = [
                    {"id": check_id, "status": "PASS", "evidence": ["evidence/" + check_id + ".log"]}
                    for check_id in ("brain_imports", "api_health", "persistent_state", "readiness_state", "task_intake")
                ]
            if check["id"] == "internal_verification":
                evidence["commands"] = ["python -m unittest"]
                evidence["exit_code"] = 0
                evidence["checks"] = [{"name": "Brain internal verification", "status": "PASS"}]
                evidence["details"]["verification_checks"] = [
                    {"id": check_id, "status": "PASS", "evidence": ["evidence/" + check_id + ".log"]}
                    for check_id in ("evidence_validation", "state_persistence", "assessment_gate", "recovery_routing", "readiness_dispatcher")
                ]
                evidence["details"]["test_suites"] = [{
                    "suite": "Intelligent Brain internal tests", "total": 10,
                    "passed": 10, "failed": 0, "errors": 0, "exit_code": 0
                }]
            if check["id"] == "engineer_profiles":
                evidence["engineer_profiles"] = list(brain.ENGINEERS)
            if check["id"] == "brain_autonomous_evolution":
                evidence["evolution_manager_status"] = "AVAILABLE"
                evidence["test_suite_status"] = "PASS"
                evidence["evolution_mcp_tools_verified"] = True
                evidence["brain_evolution_probe"] = {
                    "status": "PASS", "method": "Capability discovery and proposal-planning dry-run",
                    "evidence": ["evidence/brain-evolution-probe.log"],
                    "persistent_changes": []
                }
            if check["id"] == "engineer_team_activation":
                evidence["dispatch_mode"] = "PARALLEL_BROADCAST"
                evidence["broadcast_evidence"] = ["evidence/parallel-broadcast.log"]
                evidence["engineer_reports"] = [
                    {
                        "engineer": name, "engineer_name": name,
                        "execution_id": "readiness-" + str(index),
                        "activation_status": "ACTIVATED",
                        "domain_readiness_checks": [],
                        "inspection": {
                            "domain": name, "inspected_paths": ["workspace/"],
                            "existing_assets": [], "missing_items": ["product source not present"]
                        },
                        "findings": ["Workspace inspection completed."],
                        "risks": [], "missing_requirements": [],
                        "improvement_proposals": [], "evidence": ["evidence/" + str(index) + ".log"],
                        "no_product_changes": True
                    }
                    for index, name in enumerate(brain.ENGINEERS)
                ]
            if check["id"] == "engineer_autonomous_evolution":
                evidence["engineer_evolution_reports"] = [
                    {"engineer": name, "evolution_probe": {
                        "status": "NO_GAP", "method": "Capability discovery dry-run",
                        "evidence": ["evidence/" + name.replace(" ", "_") + "-evolution.log"],
                        "persistent_changes": []
                    }} for name in brain.ENGINEERS
                ]
            if check["id"] == "tool_management":
                evidence["engineer_tool_reports"] = [
                    {"engineer": name, "tool_needs": []} for name in brain.ENGINEERS
                ]
                evidence["details"]["tool_results"] = []
            if check["id"] == "system_integration":
                evidence["details"]["integration_verification"] = {
                    "session_id": "readiness-test-session",
                    "message_flows": [
                        {"source": source, "target": target, "status": "PASS",
                         "evidence": ["evidence/integration-" + str(index) + ".log"]}
                        for index, (source, target) in enumerate([
                            ("MCP Server", "Intelligent Brain"),
                            ("Intelligent Brain", "Intelligent Agent"),
                            ("Intelligent Agent", "25 Engineers"),
                            ("25 Engineers", "Intelligent Brain"),
                            ("QA Automation Engineer", "Intelligent Brain"),
                            ("QA Testing Engineer", "Intelligent Brain"),
                            ("Intelligent Brain", "Intelligent Agent (consolidated report)"),
                        ])
                    ]
                }
            if check["id"] == "failure_recovery":
                evidence["details"]["recovery_drill"] = {
                    "scenarios": [
                        {
                            "scenario": scenario,
                            "failure_injected": True,
                            "detected": True,
                            "owner_routed_to": owner,
                            "recovery_result": "PASS",
                            "retest_result": "PASS",
                            "isolated_test_fixture": True,
                            "evidence": ["evidence/recovery-" + scenario.lower() + ".log"],
                        }
                        for scenario, owner in [
                            ("PROJECT_DEFECT", "Backend Engineer"),
                            ("SYSTEM_FAILURE", "Intelligent Brain"),
                        ]
                    ]
                }
            if check["id"] == "qa_automation":
                evidence["details"]["test_suites"] = [{
                    "suite": "Intelligent Agent framework", "total": 39,
                    "passed": 36, "failed": 1, "errors": 2, "exit_code": 1
                }]
                with self.assertRaises(ValueError):
                    brain.record_runtime_check(check["id"], "PASS", evidence)
                evidence["details"]["test_suites"] = [{
                    "suite": "Intelligent Agent framework", "total": 39,
                    "passed": 39, "failed": 0, "errors": 0, "exit_code": 0
                }]
            if check["id"] == "mcp_live_connection":
                evidence["details"]["mcp_handshake"] = {
                    "transport": "stdio",
                    "protocol_version": "2024-11-05",
                    "session_id": "readiness-test-session",
                    "initialized": True,
                    "tools_list_verified": True,
                    "tool_invocation_verified": True,
                    "evidence": ["evidence/mcp_live_connection.log"],
                }
            if check["id"] in ("mcp_live_connection", "workspace_environment", "engineer_team_activation"):
                evidence["host_execution"] = {
                    "executor": "Kilo Code",
                    "session_id": "readiness-test-session",
                    "commands": ["readiness host verification " + check["id"]],
                    "artifacts": ["evidence/host-" + check["id"] + ".log"],
                }
            result = "PASS"
            if check["id"] == "qa_testing_build":
                evidence["details"]["application_discovery"] = {
                    "complete": True, "targets": [], "searched_paths": ["workspace/**"],
                    "no_targets_confirmed": True,
                    "project_root": "/workspaces/Instructions",
                    "project_root_scanned": True,
                    "build_output_roots_scanned": True,
                    "excluded_paths": []
                }
                evidence["details"]["qa_assessment"] = {
                    "decision": "NOT_APPLICABLE", "reason": "Fresh workspace has no testable application target."
                }
                evidence["discovery_basis"] = "No application source or runnable target found."
                result = "NOT_APPLICABLE"
            current = brain.readiness_status()
            if check["id"] not in current["dispatched"]:
                brain.readiness_next()
                current = brain.readiness_status()
            self.assertIn(check["id"], current["dispatched"], check["id"] + " should be dispatched after its dependencies pass")
            brain.record_runtime_check(check["id"], result, evidence)

        self.assertEqual(brain.readiness_status()["status"], "READY")
        self.assertEqual(brain.readiness_next()["status"], "COMPLETE")

    def test_integration_and_recovery_readiness_reject_unproven_claims(self):
        for check_id in ("system_integration", "failure_recovery"):
            brain.readiness_plan()
            with brain.connect() as db:
                state = brain._active_readiness(db)
                state["dispatched"] = [check_id]
                brain._save_readiness(db, state)
            with self.subTest(check_id=check_id):
                with self.assertRaises(ValueError):
                    brain.record_runtime_check(
                        check_id, "PASS",
                        {
                            "summary": "Unsubstantiated readiness claim",
                            "artifacts": ["evidence/" + check_id + ".log"],
                            "details": {},
                        },
                    )

    def test_readiness_engineer_gate_rejects_incomplete_roster(self):
        brain.readiness_plan()
        with brain.connect() as db:
            state = brain._active_readiness(db)
            state["dispatched"] = ["engineer_team_activation"]
            brain._save_readiness(db, state)
        with self.assertRaises(ValueError):
            brain.record_runtime_check(
                "engineer_team_activation", "PASS",
                {
                    "summary": "Only one engineer responded",
                    "artifacts": ["evidence/engineer-team.log"],
                    "host_execution": {
                        "executor": "Kilo Code", "session_id": "incomplete-roster",
                        "commands": ["parallel engineer activation"],
                        "artifacts": ["evidence/host-engineer-team.log"],
                    },
                    "dispatch_mode": "PARALLEL_BROADCAST",
                    "broadcast_evidence": ["evidence/partial-broadcast.log"],
                    "engineer_reports": [
                        {"engineer": brain.ENGINEERS[0], "activation_status": "ACTIVATED"}
                    ],
                },
            )

    def test_brain_runtime_readiness_rejects_claim_without_named_execution_evidence(self):
        weak = {
            "summary": "Brain runtime seems ready",
            "commands": ["python -m compileall"],
            "exit_code": 0,
            "checks": [{"name": "compile", "status": "PASS"}],
            "artifacts": ["evidence/brain-runtime.log"],
            "details": {"observed": True},
        }
        with self.assertRaises(ValueError):
            brain.validate_brain_readiness_evidence(
                weak, "Brain runtime",
                ["brain_imports", "api_health", "persistent_state", "readiness_state", "task_intake"]
            )

    def test_brain_internal_readiness_requires_all_self_test_gates(self):
        incomplete = {
            "summary": "Brain tests executed",
            "commands": ["python -m unittest"],
            "exit_code": 0,
            "checks": [{"name": "unit tests", "status": "PASS"}],
            "artifacts": ["evidence/brain-tests.log"],
            "details": {
                "verification_checks": [
                    {"id": "evidence_validation", "status": "PASS", "evidence": ["evidence/validation.log"]}
                ],
                "test_suites": [{
                    "suite": "Brain", "total": 5, "passed": 5,
                    "failed": 0, "errors": 0, "exit_code": 0
                }],
            },
        }
        with self.assertRaises(ValueError):
            brain.validate_brain_readiness_evidence(
                incomplete, "Brain internal verification",
                ["evidence_validation", "state_persistence", "assessment_gate", "recovery_routing", "readiness_dispatcher"],
                require_test_suites=True
            )

    def test_readiness_fail_requires_recovery_before_next_action(self):
        brain.readiness_plan()
        action = brain.readiness_next()
        result = brain.record_runtime_check(
            action["actions"][0]["check_id"], "FAIL",
            {"summary": "The runtime check failed", "artifacts": ["evidence/failure.log"]},
        )
        self.assertEqual(result["readiness_status"], "RECOVERY_REQUIRED")
        self.assertEqual(brain.readiness_next()["status"], "RECOVERY_REQUIRED")


if __name__ == "__main__":
    unittest.main()
