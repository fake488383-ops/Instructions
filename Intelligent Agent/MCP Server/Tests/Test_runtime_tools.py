"""Tests for central MCP permission and workspace controls."""
import json, tempfile, unittest
from types import SimpleNamespace
from unittest.mock import patch
from pathlib import Path
from Permission_admin import review_request
import Runtime_tools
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
        self.state_path = self.root / "Intelligent Agent" / "Intelligent Brain" / "runtime" / "state" / "mcp_evidence.json"
        self.state_path.parent.mkdir(parents=True)
        roles = [
            "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
            "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
            "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
            "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
            "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
            "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
            "QA Automation Engineer", "QA Testing Engineer",
        ]
        activities = []
        for role in roles:
            payload = {"decision": "APPLICABLE", "findings": ["reviewed"], "risks": [],
                       "missing_requirements": [], "improvement_proposals": []}
            if role not in {"QA Automation Engineer", "QA Testing Engineer"}:
                payload.update({"technical_plan": ["Domain plan"], "planned_files": [],
                                "execution_dependencies": []})
            activities.append({"stage": "assessment", "actor": role, "status": "PASS",
                               "evidence": json.dumps(payload)})
            activities.append({"stage": "activation", "actor": role, "status": "PASS",
                               "evidence": "Role activated and ready"})
        task = {"created_at": "2026-12-20T12:00:00+00:00", "activities": activities}
        self.state_path.write_text(json.dumps({"tasks": {"TEST-TASK": task}}), encoding="utf-8")
        self.server = FakeMCP()
        register_runtime_tools(self.server, self.root, self.policy, self.state_path)
        self.tools = self.server.tools
    def tearDown(self): self.temp.cleanup()
    def approve(self, result):
        return review_request(self.policy, result["request"]["request_id"], "APPROVE", "Local owner approval")
    def test_read_and_discovery_available_by_default(self):
        (self.root / "readme.txt").write_text("hello", encoding="utf-8")
        self.assertEqual(self.tools["workspace_read_file"]("readme.txt")["content"], "hello")
        self.assertIn("commands", self.tools["discover_tools"]())
    def test_missing_assessment_state_fails_closed(self):
        server = FakeMCP()
        register_runtime_tools(server, self.root, self.root / "runtime" / "no-state.json", None)
        with self.assertRaises(PermissionError):
            server.tools["workspace_write_file"]("src/no-gate.txt", "must not write")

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
        entry = self.root / "Intelligent Agent" / "Intelligent Brain" / "Runtime" / "Brain.py"
        entry.parent.mkdir(parents=True)
        entry.write_text("print('readiness')", encoding="utf-8")
        with patch.object(Runtime_tools.subprocess, "run", return_value=SimpleNamespace(returncode=0, stdout="VERIFICATION_INCOMPLETE", stderr="")):
            result = self.tools["run_project_command"](
                "python", ["Intelligent Agent/Intelligent Brain/Runtime/Brain.py", "--readiness-status"]
            )
        self.assertEqual(result["status"], "PASS")
        self.assertIn("VERIFICATION_INCOMPLETE", result["stdout"])

    def test_arbitrary_code_and_installs_rejected(self):
        cases = (("python", ["-c", "print(1)"]), ("node", ["-e", "process.exit(0)"]),
                 ("npm", ["install"]), ("git", ["push"]), ("git", ["reset", "--hard"]))
        for command, args in cases:
            with self.subTest(command=command, args=args):
                with self.assertRaises(PermissionError): self.tools["run_project_command"](command, args)
    def test_python_packages_install_only_inside_tool_manager(self):
        with patch.object(Runtime_tools.subprocess, "run", return_value=SimpleNamespace(returncode=0, stdout="installed", stderr="")) as run:
            result = self.tools["install_python_packages"](["sample-package==1.2.3"])
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["install_target"], "Intelligent Agent/Tool Manager/python-packages")
        self.assertIn("--target", run.call_args.args[0])
        with self.assertRaises(ValueError):
            self.tools["install_python_packages"](["https://example.invalid/package.whl"])

    def test_tool_manager_cleanup_audit_is_non_destructive_and_reports_candidates(self):
        result = self.tools["tool_manager_cleanup_audit"]()
        self.assertEqual(result["status"], "PASS")
        self.assertTrue(result["audit_completed"])
        self.assertFalse(result["deletion_performed"])
        self.assertIn("cleanup_candidates", result)

    def test_tool_manager_cleanup_plan_requires_all_safety_checks(self):
        usage = self.root / "Intelligent Agent" / "Intelligent Brain" / "runtime" / "tool_usage.json"
        usage.parent.mkdir(parents=True)
        from datetime import datetime, timedelta, timezone
        usage.write_text(json.dumps({"old-tool": {"tool_name": "old-tool", "last_used_at":
            (datetime.now(timezone.utc) - timedelta(days=40)).isoformat(), "consumers": [], "dependencies": []}}))
        safe = self.tools["tool_manager_cleanup_plan"]("old-tool", 0, 0, False, False, False, False)
        self.assertEqual(safe["status"], "READY_FOR_HOST_REMOVAL")
        unsafe = self.tools["tool_manager_cleanup_plan"]("old-tool", 1, 0, False, False, False, False)
        self.assertEqual(unsafe["status"], "RETAIN")
        self.assertFalse(safe["deletion_performed"])

    def test_project_exe_launch_is_workspace_scoped(self):
        artifact = self.root / "build" / "sample.exe"
        artifact.parent.mkdir()
        artifact.write_bytes(b"test artifact")
        with patch.object(Runtime_tools.subprocess, "Popen", return_value=SimpleNamespace(pid=4321)):
            result = self.tools["launch_project_application"]("build/sample.exe", cwd="build")
        self.assertEqual(result["status"], "STARTED")
        self.assertEqual(result["pid"], 4321)
        self.assertEqual(result["artifact_path"], "build/sample.exe")
        with self.assertRaises(ValueError):
            self.tools["launch_project_application"]("../outside.exe")

    def test_workspace_mutation_is_blocked_until_all_25_assessments(self):
        state_path = self.root / "Intelligent Agent" / "Intelligent Brain" / "runtime" / "state" / "mcp_evidence.json"
        state_path.parent.mkdir(parents=True)
        task = {"created_at": "2026-12-20T12:00:00+00:00", "activities": []}
        state_path.write_text(json.dumps({"tasks": {"T-GATE": task}}), encoding="utf-8")
        gated = FakeMCP()
        gated_policy = self.root / "runtime" / "gated_permissions.json"
        register_runtime_tools(gated, self.root, gated_policy, state_path)
        with self.assertRaises(PermissionError):
            gated.tools["workspace_write_file"]("src/blocked.txt", "no write before 25/25")
        roles = [
            "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
            "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
            "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
            "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
            "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
            "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
            "QA Automation Engineer", "QA Testing Engineer",
        ]
        for role in roles:
            payload = {"decision": "APPLICABLE", "findings": ["reviewed"], "risks": [],
                       "missing_requirements": [], "improvement_proposals": []}
            if role not in {"QA Automation Engineer", "QA Testing Engineer"}:
                payload.update({"technical_plan": ["Domain plan"], "planned_files": [],
                                "execution_dependencies": []})
            evidence = json.dumps(payload)
            task["activities"].append({"stage": "assessment", "actor": role, "status": "PASS", "evidence": evidence})
        state_path.write_text(json.dumps({"tasks": {"T-GATE": task}}), encoding="utf-8")
        with self.assertRaises(PermissionError):
            gated.tools["workspace_write_file"]("src/blocked-unactivated.txt", "activations still missing")
        for role in roles:
            task["activities"].append({"stage": "activation", "actor": role, "status": "PASS",
                                       "evidence": "Role activated and ready"})
        state_path.write_text(json.dumps({"tasks": {"T-GATE": task}}), encoding="utf-8")
        self.assertEqual(gated.tools["workspace_write_file"]("src/allowed.txt", "after 25/25")["status"], "WRITTEN")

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
