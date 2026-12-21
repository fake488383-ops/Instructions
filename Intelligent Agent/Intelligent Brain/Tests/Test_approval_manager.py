import sys
import tempfile
import unittest
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME))
from ApprovalManager import ApprovalManager, classify_action


class StandingAuthorizationTests(unittest.TestCase):
    def test_project_file_change_is_covered_without_prompt(self):
        grant = {"status": "ACTIVE", "scopes": {"PROJECT_WORKSPACE": True}}
        result = classify_action({"operation": "edit_scoped_file", "description": "Fix project source", "paths": ["src/app.py"]}, grant)
        self.assertEqual(result["classification"], "STANDING_AUTHORIZED")
        self.assertFalse(result["approval_required"])

    def test_managed_tool_install_is_covered(self):
        grant = {"status": "ACTIVE", "scopes": {"MANAGED_TOOLCHAIN": True}}
        result = classify_action({"operation": "install_managed_tool", "description": "Install MCP adapter", "scope": "MANAGED_TOOLCHAIN", "install_target": "Intelligent Agent/Tool Manager/venv"}, grant)
        self.assertEqual(result["classification"], "STANDING_AUTHORIZED")

    def test_global_install_is_not_covered(self):
        grant = {"status": "ACTIVE", "scopes": {"MANAGED_TOOLCHAIN": True}}
        result = classify_action({"operation": "install_managed_tool", "description": "Install global Python package", "scope": "MANAGED_TOOLCHAIN", "install_target": "C:/Program Files/Python", "global_install": True}, grant)
        self.assertTrue(result["approval_required"])

    def test_parent_path_traversal_is_not_covered(self):
        grant = {"status": "ACTIVE", "scopes": {"PROJECT_WORKSPACE": True}}
        result = classify_action({"operation": "edit_scoped_file", "description": "Write outside project", "paths": ["../outside.txt"]}, grant)
        self.assertEqual(result["classification"], "OUT_OF_SCOPE")

    def test_project_bound_mcp_config_is_covered(self):
        grant = {"status": "ACTIVE", "scopes": {"USER_SCOPED_IDE_MCP": True}}
        result = classify_action({"operation": "edit_ide_mcp_config", "description": "Bind project MCP server", "scope": "USER_SCOPED_IDE_MCP", "target_app": "OpenCode", "project_binding": True, "config_path": "C:/Users/user/AppData/Roaming/opencode/opencode.json"}, grant)
        self.assertFalse(result["approval_required"])

    def test_user_level_ide_restart_is_covered_but_admin_is_not(self):
        grant = {"status": "ACTIVE", "scopes": {"USER_LEVEL_IDE_OS": True}}
        action = {"operation": "restart_ide", "description": "Restart connected IDE", "scope": "USER_LEVEL_IDE_OS", "target_app": "OpenCode"}
        self.assertFalse(classify_action(action, grant)["approval_required"])
        action["requires_admin"] = True
        self.assertTrue(classify_action(action, grant)["approval_required"])

    def test_agents_file_is_protected(self):
        grant = {"status": "ACTIVE", "scopes": {"PROJECT_WORKSPACE": True}}
        result = classify_action({"operation": "edit_scoped_file", "description": "Edit roadmap", "paths": ["AGENTS.md"]}, grant)
        self.assertEqual(result["classification"], "PROTECTED_BLOCK")

    def test_standing_grant_persists_and_can_be_revoked(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = ApprovalManager(Path(tmp) / "approval.json", Path(tmp) / "standing.json")
            grant = manager.get_standing_authorization()
            self.assertEqual(grant["status"], "ACTIVE")
            self.assertEqual(manager.get_standing_authorization()["grant_id"], grant["grant_id"])
            self.assertEqual(manager.revoke_standing_authorization()["status"], "REVOKED")
            self.assertEqual(manager.get_standing_authorization()["status"], "REVOKED")

    def test_uncovered_action_keeps_same_task_open(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = ApprovalManager(Path(tmp) / "approval.json", Path(tmp) / "standing.json")
            result = manager.evaluate_or_request("TASK-1", {"operation": "change_system_firewall", "description": "Modify firewall", "scope": "USER_LEVEL_IDE_OS", "target_app": "OpenCode"})
            self.assertEqual(result["status"], "APPROVAL_REQUIRED")
            self.assertTrue(result["task_must_remain_open"])


if __name__ == "__main__":
    unittest.main()
