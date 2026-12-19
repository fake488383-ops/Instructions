"""Tests for central MCP permission and workspace controls."""
import json, tempfile, unittest
from types import SimpleNamespace
from unittest.mock import patch
from pathlib import Path
from Permission_admin import review_request
from Runtime_tools import register_runtime_tools

class FakeMCP:
    def __init__(self): self.tools = {}
    def tool(self):
        def decorate(function): self.tools[function.__name__] = function; return function
        return decorate

class RuntimeToolsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.root = Path(self.temp.name)
        self.policy = self.root / "runtime" / "permissions.json"; self.policy.parent.mkdir()
        self.server = FakeMCP(); register_runtime_tools(self.server, self.root, self.policy)
        self.tools = self.server.tools
    def tearDown(self): self.temp.cleanup()
    def approve(self, result):
        return review_request(self.policy, result["request"]["request_id"], "APPROVE", "Local owner approval")
    def test_read_and_discovery_available_by_default(self):
        (self.root / "readme.txt").write_text("hello", encoding="utf-8")
        self.assertEqual(self.tools["workspace_read_file"]("readme.txt")["content"], "hello")
        self.assertIn("commands", self.tools["discover_tools"]())
    def test_project_workspace_writes_are_pre_authorized(self):
        self.assertNotIn("review_permission_request", self.tools)
        self.assertIn("workspace.write", self.tools["permission_status"]()["granted_scopes"])
        self.assertEqual(self.tools["workspace_write_file"]("src/a.txt", "hello")["status"], "WRITTEN")

    def test_client_cannot_review_its_own_restricted_permission_request(self):
        self.assertNotIn("review_permission_request", self.tools)
        result = self.tools["request_permission"]("git.write", "Need Git write access")
        self.assertEqual(result["status"], "APPROVAL_REQUIRED")
        self.approve(result)
    def test_narrow_project_checks_are_pre_authorized(self):
        self.assertIn("command.execute", self.tools["permission_status"]()["granted_scopes"])
        result = self.tools["run_project_command"]("python", ["--version"])
        self.assertEqual(result["status"], "PASS")
    def test_engine_readiness_cli_is_an_explicit_safe_command_profile(self):
        entry = self.root / "Intelligent Agent" / "Intelligent Engine" / "Runtime/Engine.py"
        entry.parent.mkdir(parents=True)
        entry.write_text("print('readiness')", encoding="utf-8")
        with patch("Runtime_tools.subprocess.run", return_value=SimpleNamespace(returncode=0, stdout="VERIFICATION_INCOMPLETE", stderr="")):
            result = self.tools["run_project_command"](
                "python", ["Intelligent Agent/Intelligent Engine/Runtime/Engine.py", "--readiness-status"]
            )
        self.assertEqual(result["status"], "PASS")
        self.assertIn("VERIFICATION_INCOMPLETE", result["stdout"])

    def test_intelligent_agent_orchestrator_cli_is_a_bounded_command_profile(self):
        entry = self.root / "Intelligent Agent" / "Runtime" / "Orchestrator.py"
        entry.parent.mkdir(parents=True)
        entry.write_text("print('cohort')", encoding="utf-8")
        with patch("Runtime_tools.subprocess.run", return_value=SimpleNamespace(returncode=0, stdout='{"status":"READY_TO_DISPATCH"}', stderr="")):
            result = self.tools["run_project_command"](
                "python", ["Intelligent Agent/Runtime/Orchestrator.py", "prepare",
                           "--task-id", "TASK-1", "--prompt", "Assess project", "--parallel-subagents"]
            )
        self.assertEqual(result["status"], "PASS")
        self.assertIn("READY_TO_DISPATCH", result["stdout"])
        with self.assertRaises(PermissionError):
            self.tools["run_project_command"](
                "python", ["Intelligent Agent/Runtime/Orchestrator.py", "anything", "--unsafe"]
            )

    def test_orchestrator_prepare_accepts_bounded_capability_evidence_file(self):
        entry = self.root / "Intelligent Agent" / "Runtime" / "Orchestrator.py"
        entry.parent.mkdir(parents=True)
        entry.write_text("print('cohort')", encoding="utf-8")
        tasks = self.root / "Intelligent Agent" / "Runtime" / "tasks"
        tasks.mkdir(parents=True)
        evidence = tasks / "capability.json"
        evidence.write_text("{}", encoding="utf-8")
        with patch("Runtime_tools.subprocess.run", return_value=SimpleNamespace(returncode=0, stdout='{"status":"READY_TO_DISPATCH"}', stderr="")):
            result = self.tools["run_project_command"](
                "python", ["Intelligent Agent/Runtime/Orchestrator.py", "prepare",
                           "--task-id", "TASK-2", "--prompt", "Assess",
                           "--parallel-subagents", "--parallel-capability-evidence",
                           "Intelligent Agent/Runtime/tasks/capability.json"]
            )
        self.assertEqual(result["status"], "PASS")
        self.assertIn("READY_TO_DISPATCH", result["stdout"])

    def test_orchestrator_validation_requires_reports_inside_agent_runtime(self):
        entry = self.root / "Intelligent Agent" / "Runtime" / "Orchestrator.py"
        entry.parent.mkdir(parents=True)
        entry.write_text("print('validate')", encoding="utf-8")
        reports = self.root / "Intelligent Agent" / "Runtime" / "tasks" / "reports.json"
        reports.parent.mkdir(parents=True)
        reports.write_text("[]", encoding="utf-8")
        with patch("Runtime_tools.subprocess.run", return_value=SimpleNamespace(returncode=0, stdout='{"status":"WAITING_FOR_ASSESSMENTS"}', stderr="")):
            result = self.tools["run_project_command"](
                "python", ["Intelligent Agent/Runtime/Orchestrator.py", "validate",
                           "--task-id", "TASK-1", "--reports-file",
                           "Intelligent Agent/Runtime/tasks/reports.json"]
            )
        self.assertEqual(result["status"], "PASS")
        self.assertIn("WAITING_FOR_ASSESSMENTS", result["stdout"])
        with self.assertRaises(PermissionError):
            self.tools["run_project_command"](
                "python", ["Intelligent Agent/Runtime/Orchestrator.py", "validate",
                           "--task-id", "TASK-1", "--reports-file", "readme.txt"]
            )

    def test_arbitrary_code_and_installs_rejected(self):
        cases = (("python", ["-c", "print(1)"]), ("node", ["-e", "process.exit(0)"]),
                 ("npm", ["install"]), ("git", ["push"]), ("git", ["reset", "--hard"]))
        for command, args in cases:
            with self.subTest(command=command, args=args):
                with self.assertRaises(PermissionError): self.tools["run_project_command"](command, args)
    def test_python_packages_install_only_inside_tool_manager(self):
        def fake_pip(command, **kwargs):
            target = Path(command[command.index("--target") + 1])
            package = target / "sample_pkg"
            dist_info = target / "sample_package-1.2.3.dist-info"
            package.mkdir(parents=True)
            dist_info.mkdir(parents=True)
            (package / "__init__.py").write_text("VALUE = 1\n", encoding="utf-8")
            (dist_info / "METADATA").write_text(
                "Metadata-Version: 2.1\nName: sample-package\nVersion: 1.2.3\n", encoding="utf-8"
            )
            (dist_info / "RECORD").write_text(
                "sample_pkg/__init__.py,,\nsample_package-1.2.3.dist-info/METADATA,,\n"
                "sample_package-1.2.3.dist-info/RECORD,,\n", encoding="utf-8"
            )
            return SimpleNamespace(returncode=0, stdout="installed", stderr="")

        with patch("Runtime_tools.subprocess.run", side_effect=fake_pip) as run:
            result = self.tools["install_python_packages"](["sample-package==1.2.3"], "Backend Engineer", "IS-TOOLS-001")
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["install_target"], "Intelligent Agent/Tool Manager")
        self.assertEqual(result["usage_record"], "Intelligent Agent/Intelligent Engine/Runtime/tool_usage.json")
        self.assertEqual(result["pythonpath"], str(self.root / "Intelligent Agent" / "Tool Manager"))
        self.assertIn("--target", run.call_args.args[0])
        self.assertTrue((self.root / "Intelligent Agent" / "Tool Manager" / "sample_pkg" / "__init__.py").is_file())
        with self.assertRaises(ValueError):
            self.tools["install_python_packages"](["https://example.invalid/package.whl"], "Backend Engineer", "IS-TOOLS-001")

    def test_real_managed_tool_use_updates_usage_timestamp_and_count(self):
        usage = self.root / "Intelligent Agent" / "Intelligent Engine" / "Runtime" / "tool_usage.json"
        usage.parent.mkdir(parents=True)
        usage.write_text(json.dumps({
            "pytest": {"tool_name": "pytest", "last_used_at": "2000-01-01T00:00:00+00:00",
                       "usage_count": 2, "consumers": ["QA Automation Engineer"]}
        }), encoding="utf-8")
        result = self.tools["record_managed_tool_usage"](
            "pytest", "QA Automation Engineer", "IS-QA-002", "pytest -q Tests completed with exit code 0"
        )
        saved = json.loads(usage.read_text(encoding="utf-8"))["pytest"]
        self.assertEqual(result["status"], "USAGE_RECORDED")
        self.assertEqual(saved["usage_count"], 3)
        self.assertEqual(saved["last_used_task_id"], "IS-QA-002")
        self.assertIn("QA Automation Engineer", saved["consumers"])

    def test_cleanup_retains_old_tool_when_active_task_reports_use(self):
        usage = self.root / "Intelligent Agent" / "Intelligent Engine" / "Runtime" / "tool_usage.json"
        usage.parent.mkdir(parents=True)
        usage.write_text(json.dumps({
            "pytest": {"tool_name": "pytest", "last_used_at": "2000-01-01T00:00:00+00:00"}
        }), encoding="utf-8")
        result = self.tools["cleanup_unused_managed_tools"](
            ["pytest"], [], [], [],
            "Inspected active task state and running consumers; pytest is not required by current work."
        )
        self.assertEqual(result["retention_days"], 30)
        self.assertEqual(result["results"][0]["status"], "RETAIN")
        self.assertTrue(usage.exists())

    def test_cleanup_removes_only_verified_unused_tool_manager_distribution(self):
        tool_root = self.root / "Intelligent Agent" / "Tool Manager"
        package = tool_root / "sample_pkg"
        dist_info = tool_root / "sample_pkg-1.0.dist-info"
        package.mkdir(parents=True)
        dist_info.mkdir(parents=True)
        (package / "__init__.py").write_text("VALUE = 1\n", encoding="utf-8")
        (dist_info / "METADATA").write_text("Metadata-Version: 2.1\nName: sample-pkg\nVersion: 1.0\n", encoding="utf-8")
        (dist_info / "RECORD").write_text(
            "sample_pkg/__init__.py,,\nsample_pkg-1.0.dist-info/METADATA,,\nsample_pkg-1.0.dist-info/RECORD,,\n",
            encoding="utf-8",
        )
        usage = self.root / "Intelligent Agent" / "Intelligent Engine" / "Runtime" / "tool_usage.json"
        usage.parent.mkdir(parents=True)
        usage.write_text(json.dumps({
            "sample-pkg": {"tool_name": "sample-pkg", "last_used_at": "2000-01-01T00:00:00+00:00"}
        }), encoding="utf-8")

        result = self.tools["cleanup_unused_managed_tools"](
            [], [], [], [],
            "Checked active tasks, running consumers, rollback needs and current task requirements; none use sample-pkg."
        )

        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["results"][0]["status"], "REMOVED")
        self.assertFalse(package.exists())
        self.assertFalse(dist_info.exists())
        self.assertEqual(json.loads(usage.read_text(encoding="utf-8")), {})

    def test_project_exe_launch_is_workspace_scoped(self):
        artifact = self.root / "build" / "sample.exe"
        artifact.parent.mkdir()
        artifact.write_bytes(b"test artifact")
        with patch("Runtime_tools.subprocess.Popen", return_value=SimpleNamespace(pid=4321)):
            result = self.tools["launch_project_application"]("build/sample.exe", cwd="build")
        self.assertEqual(result["status"], "STARTED")
        self.assertEqual(result["pid"], 4321)
        self.assertEqual(result["artifact_path"], "build/sample.exe")
        with self.assertRaises(ValueError):
            self.tools["launch_project_application"]("../outside.exe")

    def test_denied_permission_stays_denied(self):
        result = self.tools["request_permission"]("browser.automation", "Need browser test")
        denied = review_request(self.policy, result["request"]["request_id"], "DENY", "Not approved")
        self.assertEqual(denied["status"], "DENIED")
        self.assertNotIn("browser.automation", self.tools["permission_status"]()["granted_scopes"])
    def test_path_traversal_and_protected_files_rejected(self):
        with self.assertRaises(ValueError): self.tools["workspace_read_file"]("../outside.txt")
        with self.assertRaises(PermissionError): self.tools["workspace_write_file"]("AGENTS.md", "changed")
    def test_sensitive_files_blocked_and_hidden(self):
        (self.root / ".env").write_text("SECRET=x", encoding="utf-8")
        with self.assertRaises(PermissionError): self.tools["workspace_read_file"](".env")
        self.assertNotIn(".env", [x["name"] for x in self.tools["workspace_overview"]()["entries"]])
    def test_policy_persists_after_local_approval(self):
        result = self.tools["request_permission"]("git.write", "Need commit")
        review_request(self.policy, result["request"]["request_id"], "APPROVE")
        self.assertIn("git.write", json.loads(self.policy.read_text())["grants"])
    def test_unknown_scope_rejected(self):
        with self.assertRaises(ValueError): self.tools["request_permission"]("root.admin", "Need admin")

if __name__ == "__main__": unittest.main()
