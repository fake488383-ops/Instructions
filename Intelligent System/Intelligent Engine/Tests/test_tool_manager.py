import importlib.util
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[2] / "Tool Manager" / "tool_manager.py"
SPEC = importlib.util.spec_from_file_location("central_tool_manager_test", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
ToolManager = MODULE.ToolManager


class Adapter:
    def __init__(self):
        self.installs, self.removals = [], []
    def discover_tools(self, request):
        return [{"name": "Playwright", "version": "1.2"}, {"name": "Playwright", "version": "1.2"}, {"name": "pytest", "version": "8"}]
    def install_tool(self, request):
        self.installs.append(request)
        return {"status": "installed"}
    def list_installed_tools(self):
        return [{"name": "Playwright", "version": "1.2"}, {"name": "pytest", "version": "8"}]
    def check_tool_dependencies(self, tool):
        return {"safe_to_remove": True, "dependents": []}
    def uninstall_tool(self, request):
        self.removals.append(request)
        return {"status": "removed", "rollback_ready": True}
    def check_tool_updates(self, registry):
        return []
    def update_tool(self, request):
        return {"status": "updated"}


class CentralToolManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "registry.json"
        self.adapter = Adapter()
        self.manager = ToolManager(self.adapter, self.path)
    def tearDown(self):
        self.temp.cleanup()
    def test_deduplicates_discovery(self):
        self.assertEqual(len(self.manager.discover_tools({}, "Frontend Engineer", "frontend")), 2)
    def test_usage_marks_frequent(self):
        self.manager.record_usage({"name": "pytest", "version": "8"}, "QA Automation Engineer")
        entry = json.loads(self.path.read_text())["tools"]["pytest@8"]
        self.assertEqual(entry["retention"], "standard")
        self.assertEqual(entry["use_count"], 1)
    def test_pinned_core_is_protected(self):
        self.manager.pin_tool({"name": "python", "version": "3.14"})
        plan = self.manager.plan_cleanup(datetime.now(timezone.utc) + timedelta(days=500))
        self.assertEqual(plan["candidates"], [])
        self.assertEqual(plan["protected"][0]["reason"], "core_or_pinned")
    def test_all_non_permanent_tools_eligible_after_30_days(self):
        self.manager.discover_tools({}, "Frontend Engineer", "frontend")
        data = json.loads(self.path.read_text())
        data["tools"]["playwright@1.2"]["first_seen"] = (datetime.now(timezone.utc) - timedelta(days=31)).isoformat()
        self.path.write_text(json.dumps(data))
        self.assertEqual(len(self.manager.plan_cleanup()["candidates"]), 1)
    def test_five_successful_uses_across_two_engineers_promote_to_permanent(self):
        tool = {"name": "Playwright", "version": "1.2"}
        for role in ["Frontend Engineer", "QA Automation Engineer", "Frontend Engineer", "QA Automation Engineer", "Frontend Engineer"]:
            self.manager.record_usage(tool, role)
        entry = json.loads(self.path.read_text())["tools"]["playwright@1.2"]
        self.assertEqual(entry["use_count"], 5)
        self.assertEqual(entry["retention"], "permanent")
        self.assertTrue(entry["pinned"])
        plan = self.manager.plan_cleanup(datetime.now(timezone.utc) + timedelta(days=500))
        self.assertNotIn("playwright@1.2", [item["key"] for item in plan["candidates"]])

    def test_five_uses_in_one_engineer_do_not_promote(self):
        tool = {"name": "Playwright", "version": "1.2"}
        for _ in range(5):
            self.manager.record_usage(tool, "Frontend Engineer")
        entry = json.loads(self.path.read_text())["tools"]["playwright@1.2"]
        self.assertEqual(entry["retention"], "standard")
        self.assertFalse(entry.get("pinned", False))

    def test_repeated_installs_alone_do_not_promote(self):
        tool = {"name": "Playwright", "version": "1.2"}
        for _ in range(5):
            self.manager.install_tool(tool, "project", {"allow": ["*"], "approval_required": [], "deny": []})
        entry = json.loads(self.path.read_text())["tools"]["playwright@1.2"]
        self.assertEqual(entry["install_count"], 5)
        self.assertEqual(entry["retention"], "standard")

    def test_cleanup_defaults_to_dry_run(self):
        self.manager.discover_tools({}, "Frontend Engineer", "frontend")
        data = json.loads(self.path.read_text())
        data["tools"]["playwright@1.2"].update({"scope": "project", "first_seen": (datetime.now(timezone.utc) - timedelta(days=31)).isoformat()})
        self.path.write_text(json.dumps(data))
        self.manager.cleanup()
        self.assertEqual(self.adapter.removals, [])

    def test_cleanup_requires_authorized_execution(self):
        self.manager.discover_tools({}, "Frontend Engineer", "frontend")
        data = json.loads(self.path.read_text())
        data["tools"]["playwright@1.2"].update({"scope": "project", "first_seen": (datetime.now(timezone.utc) - timedelta(days=31)).isoformat()})
        self.path.write_text(json.dumps(data))
        blocked = self.manager.cleanup(execute=True)
        self.assertEqual(blocked["status"], "PARTIAL")
        self.assertEqual(len(blocked["blocked"]), 1)
        self.assertEqual(self.adapter.removals, [])
        result = self.manager.cleanup(execute=True, policy={"allow": ["remove_unused_project_tool"], "approval_required": [], "deny": []})
        self.assertEqual(len(self.adapter.removals), 1)
        self.assertEqual(result["status"], "COMPLETED")

    def test_update_check_reports_unavailable(self):
        class MinimalAdapter:
            pass
        self.assertEqual(ToolManager(MinimalAdapter(), self.path).check_updates()["status"], "NOT_AVAILABLE")


    def test_install_requires_live_inventory_verification_before_registry_success(self):
        tool = {"name": "Playwright", "version": "1.2"}
        result = self.manager.install_tool(tool, "project", {"allow": ["*"], "approval_required": [], "deny": []})
        self.assertEqual(result["status"], "VERIFIED")
        self.assertTrue(result["verification"]["verified"])
        entry = json.loads(self.path.read_text())["tools"]["playwright@1.2"]
        self.assertEqual(entry["status"], "verified")
        self.assertIn("verified_at", entry)

    def test_install_does_not_claim_success_when_inventory_does_not_contain_tool(self):
        class MissingInventoryAdapter(Adapter):
            def list_installed_tools(self):
                return []
        manager = ToolManager(MissingInventoryAdapter(), self.path)
        result = manager.install_tool({"name": "missing-tool", "version": "1"}, "project",
                                      {"allow": ["*"], "approval_required": [], "deny": []})
        self.assertEqual(result["status"], "VERIFICATION_FAILED")
        self.assertFalse(result["verification"]["verified"])
        self.assertNotIn("missing-tool@1", json.loads(self.path.read_text())["tools"])

    def test_install_reports_not_available_without_live_inventory_capability(self):
        class NoInventoryAdapter:
            def install_tool(self, request):
                return {"status": "installed"}
        manager = ToolManager(NoInventoryAdapter(), self.path)
        result = manager.install_tool({"name": "pytest", "version": "8"}, "project",
                                      {"allow": ["*"], "approval_required": [], "deny": []})
        self.assertEqual(result["status"], "VERIFICATION_FAILED")
        self.assertEqual(result["verification"]["status"], "NOT_AVAILABLE")
        self.assertEqual(json.loads(self.path.read_text())["tools"], {})

    def test_install_rejects_version_mismatch_in_live_inventory(self):
        class WrongVersionAdapter(Adapter):
            def list_installed_tools(self):
                return [{"name": "Playwright", "version": "0.9"}]
        manager = ToolManager(WrongVersionAdapter(), self.path)
        result = manager.install_tool({"name": "Playwright", "version": "1.2"}, "project",
                                      {"allow": ["*"], "approval_required": [], "deny": []})
        self.assertEqual(result["status"], "VERIFICATION_FAILED")
        self.assertFalse(result["verification"]["verified"])

    def test_update_only_records_verified_success(self):
        tool = {"name": "Playwright", "version": "1.2"}
        self.manager.discover_tools({}, "QA Automation Engineer", "automated testing")
        result = self.manager.update_tool(tool, "project", {"allow": ["*"], "approval_required": [], "deny": []})
        self.assertEqual(result["status"], "VERIFIED")
        entry = json.loads(self.path.read_text())["tools"]["playwright@1.2"]
        self.assertEqual(entry["status"], "verified")
        self.assertIn("verified_at", entry)

if __name__ == "__main__":
    unittest.main()
