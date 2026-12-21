import sys
import tempfile
import unittest
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME))
from ApprovalManager import ApprovalManager, classify_action


class ApprovalManagerTests(unittest.TestCase):
    def test_small_scoped_edit_is_autonomous(self):
        result = classify_action({"operation": "edit_scoped_file", "description": "Fix a typo in a project README", "paths": ["docs/README.md"]})
        self.assertEqual(result["classification"], "ROUTINE_AUTONOMOUS")
        self.assertFalse(result["approval_required"])

    def test_external_tool_install_requires_approval(self):
        result = classify_action({"operation": "install", "description": "Install a required MCP server package", "external_dependency": True})
        self.assertEqual(result["classification"], "EXTERNAL_DEPENDENCY")
        self.assertTrue(result["approval_required"])

    def test_high_impact_change_requires_approval(self):
        result = classify_action({"operation": "edit_scoped_file", "description": "Perform a breaking public API migration", "paths": ["src/api.py"]})
        self.assertEqual(result["classification"], "HIGH_IMPACT")

    def test_agents_file_is_protected(self):
        result = classify_action({"operation": "edit_scoped_file", "description": "Edit roadmap", "paths": ["AGENTS.md"]})
        self.assertEqual(result["classification"], "PROTECTED_BLOCK")

    def test_yes_approval_resumes_same_task_and_exact_action(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = ApprovalManager(Path(tmp) / "state.json")
            pending = manager.evaluate_or_request("TASK-1", {"operation": "install", "description": "Install MCP adapter", "external_dependency": True})
            request_id = pending["request"]["request_id"]
            approved = manager.resolve(request_id, "YES")
            self.assertEqual(approved["status"], "APPROVED_RESUME_TASK")
            self.assertEqual(approved["resume"]["same_task_id"], "TASK-1")
            self.assertEqual(approved["request"]["authorization"]["action"]["description"], "Install MCP adapter")

    def test_no_rejection_continues_with_alternative(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = ApprovalManager(Path(tmp) / "state.json")
            pending = manager.evaluate_or_request("TASK-2", {"operation": "install", "description": "Install external tool", "external_dependency": True})
            result = manager.resolve(pending["request"]["request_id"], "NO")
            self.assertEqual(result["status"], "REJECTED_KEEP_TASK_OPEN")

    def test_approval_cannot_be_reused(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = ApprovalManager(Path(tmp) / "state.json")
            pending = manager.evaluate_or_request("TASK-3", {"operation": "install", "description": "Install plugin", "external_dependency": True})
            request_id = pending["request"]["request_id"]
            manager.resolve(request_id, "YES")
            again = manager.resolve(request_id, "YES")
            self.assertEqual(again["status"], "NOT_PENDING")


if __name__ == "__main__":
    unittest.main()
