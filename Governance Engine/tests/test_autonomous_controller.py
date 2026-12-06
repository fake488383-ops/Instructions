"""Unit tests for autonomous Governance controller fail-closed behavior."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

GOVERNANCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOVERNANCE_ROOT))

from Engine.autonomous_controller import AutonomousGovernanceController, _load_roles


class AutonomousControllerTests(unittest.TestCase):
    def test_no_provider_adapter_is_blocked_not_connected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "Governance Engine" / "Adapters").mkdir(parents=True)
            result = AutonomousGovernanceController(root).self_check()
            self.assertEqual(result["overall_status"], "BLOCKED")
            self.assertFalse(result["connection"]["connected_providers"])
            self.assertEqual(result["smoke_test"]["status"], "NOT RUN")

    def test_discovery_bootstraps_missing_adapter_from_active_host_context(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            template_source = GOVERNANCE_ROOT / "Adapters" / "_template"
            template_target = root / "Governance Engine" / "Adapters" / "_template"
            template_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(template_source, template_target)
            bridge = (
                "class Bridge:\n"
                "    def discover_runtime(self): return {'available': True, 'provider_id': 'sample-host'}\n"
                "    def report_runtime_version(self): return {'version': '1.0'}\n"
                "    def report_supported_agent_dispatch(self): return {'supported': True}\n"
                "    def dispatch_real_agent_session(self, role_id, work_item): return {'runtime_session_id': 's1'}\n"
                "    def retrieve_session_status(self, session_id): return {'state': 'COMPLETED'}\n"
                "    def retrieve_session_output(self, session_id): return {'output': 'test'}\n"
                "def create_bridge(config): return Bridge()\n"
            )
            result = AutonomousGovernanceController(root).discover_and_connect({
                "provider_id": "sample-host",
                "bridge_source": bridge,
                "provider_version": "1.0",
                "execution_mode": "cli",
            })
            self.assertEqual(result["adapter_bootstrap"]["status"], "CREATED_NOT_CONNECTED")
            self.assertEqual(result["connected_providers"], ["sample-host"])

    def test_missing_active_identity_never_uses_another_agents_adapter(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            template_source = GOVERNANCE_ROOT / "Adapters" / "_template"
            template_target = root / "Governance Engine" / "Adapters" / "_template"
            template_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(template_source, template_target)
            from Agent.adapter_factory import AdapterFactory
            bridge = (
                "class Bridge:\n"
                "    def discover_runtime(self): return {'available': True, 'provider_id': 'sample-host'}\n"
                "    def report_runtime_version(self): return {'version': '1.0'}\n"
                "    def report_supported_agent_dispatch(self): return {'supported': True}\n"
                "    def dispatch_real_agent_session(self, role_id, work_item): return {'runtime_session_id': 's1'}\n"
                "    def retrieve_session_status(self, session_id): return {'state': 'COMPLETED'}\n"
                "    def retrieve_session_output(self, session_id): return {'output': 'test'}\n"
                "def create_bridge(config): return Bridge()\n"
            )
            AdapterFactory(root).ensure_adapter(
                "sample-host", bridge_source=bridge,
                provider_version="1.0", execution_mode="cli",
            )
            with patch.dict(os.environ, {}, clear=True):
                result = AutonomousGovernanceController(root).discover_and_connect()
            self.assertEqual(result["status"], "BLOCKED")
            self.assertEqual(result["connected_providers"], [])
            self.assertEqual(result["ignored_other_provider_adapter_count"], 1)

    def test_not_found_session_is_not_polled_until_timeout(self):
        class MissingSessionAdapter:
            def retrieve_session_status(self, session_id):
                return {"state": "NOT_FOUND"}
        controller = AutonomousGovernanceController(timeout_seconds=5, poll_interval_seconds=1)
        result = controller._wait_for_result(MissingSessionAdapter(), "expired-session")
        self.assertEqual(result["status"], "NOT_FOUND")
        self.assertFalse(result["output_retrieved"])

    def test_role_loader_requires_exactly_35_complete_profiles(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for index in range(35):
                role = root / f"Engineer {index:02d}"
                role.mkdir()
                (role / "ENGINEER.md").write_text(f"# Engineer {index}", encoding="utf-8")
                (role / "CAPABILITY_PROFILE.json").write_text(
                    json.dumps({"engineer": role.name, "profile_id": f"role-{index}"}),
                    encoding="utf-8",
                )
            roles = _load_roles(root)
            self.assertEqual(len(roles), 35)
            self.assertEqual(roles[0]["role_id"], "Engineer 00")

    def test_task_selection_evaluates_35_profiles_but_does_not_dispatch_irrelevant_roles(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            engineers = root / "Engineering Team"
            engineers.mkdir()
            for index in range(35):
                name = f"Engineer {index:02d}"
                role = engineers / name
                role.mkdir()
                (role / "ENGINEER.md").write_text(f"# {name}", encoding="utf-8")
                profile = {
                    "engineer": name, "profile_id": f"role-{index}",
                    "domain_summary": "backend REST API development" if index == 0 else f"unrelated domain {index}",
                    "task_keywords": ["backend", "REST", "API"] if index == 0 else [f"topic{index}"],
                    "capabilities": ["API implementation"] if index == 0 else [f"skill{index}"],
                }
                (role / "CAPABILITY_PROFILE.json").write_text(json.dumps(profile), encoding="utf-8")
            (root / "Governance Engine" / "Adapters").mkdir(parents=True)
            result = AutonomousGovernanceController(root).assess_selected_engineers(
                {"title": "Fix backend REST API implementation"}
            )
            self.assertEqual(result["profiles_evaluated"], 35)
            self.assertIn("Engineer 00", result["selected_engineers"])
            self.assertNotIn("Engineer 01", result["selected_engineers"])
            self.assertEqual(result["dispatched"], 0)
            self.assertEqual(result["status"], "BLOCKED")

    def test_role_loader_rejects_incomplete_roster(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            role = root / "Only Engineer"
            role.mkdir()
            (role / "ENGINEER.md").write_text("# Engineer", encoding="utf-8")
            (role / "CAPABILITY_PROFILE.json").write_text(
                json.dumps({"engineer": role.name}), encoding="utf-8"
            )
            with self.assertRaisesRegex(RuntimeError, "Expected exactly 35"):
                _load_roles(root)


    def test_finding_owner_mapping_uses_existing_engineer_profiles_only(self):
        roles = [
            {"role_id": "Python Engineer", "profile": {
                "domain_summary": "Python runtime automation",
                "task_keywords": ["python", "automation"],
                "capabilities": ["framework testing"],
            }, "charter": ""},
            {"role_id": "Security Engineer", "profile": {
                "domain_summary": "security review",
                "task_keywords": ["security", "threat"],
                "capabilities": ["risk analysis"],
            }, "charter": ""},
        ]
        findings = [
            {"check": "Python automation tests", "detail": "python framework testing failed"},
            {"check": "Security policy", "detail": "security threat review failed"},
        ]
        assignments = AutonomousGovernanceController._rank_owners(findings, roles)
        self.assertEqual(
            [(finding["check"], owner) for finding, owner in assignments],
            [("Python automation tests", "Python Engineer"),
             ("Security policy", "Security Engineer")],
        )
        self.assertEqual(len({owner for _, owner in assignments}), 2)

    def test_finding_owner_mapping_does_not_invent_unmatched_engineers(self):
        findings = [{"check": "Unrelated failure", "detail": "no profile overlap"}]
        roles = [{"role_id": "QA Engineer", "profile": {
            "domain_summary": "manual UI testing",
            "task_keywords": ["desktop", "ui"],
            "capabilities": ["visual testing"],
        }, "charter": ""}]
        self.assertEqual(
            AutonomousGovernanceController._rank_owners(findings, roles), []
        )


    def test_initial_readiness_requires_all_35_unique_completed_sessions_and_writes_receipt(self):
        class FakeAdapter:
            def retrieve_session_status(self, session_id):
                return {"state": "COMPLETED"}
            def retrieve_session_output(self, session_id):
                return {"runtime_session_id": session_id, "role_scope": "verified"}

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "AGENTS.md").write_text("# roadmap", encoding="utf-8")
            engineers = root / "Engineering Team"
            engineers.mkdir()
            for index in range(35):
                name = f"Engineer {index:02d}"
                folder = engineers / name
                folder.mkdir()
                (folder / "ENGINEER.md").write_text(f"# {name}", encoding="utf-8")
                (folder / "CAPABILITY_PROFILE.json").write_text(
                    json.dumps({"engineer": name, "profile_id": f"role-{index}"}),
                    encoding="utf-8",
                )
            (root / "Governance Engine" / "Adapters").mkdir(parents=True)
            controller = AutonomousGovernanceController(root)
            adapter = FakeAdapter()
            controller.discover_and_connect = lambda host_adapter=None: {
                "status": "CONNECTED", "connection_attempts": [],
                "connected_providers": ["test-host"], "_connected": [("test-host", adapter)],
            }
            dispatch_count = {"value": 0}
            def dispatch(_adapter, role_id, packet):
                dispatch_count["value"] += 1
                return {"runtime_session_id": f"session-{dispatch_count['value']}",
                        "dispatch_state": "ACCEPTED"}
            controller.factory.dispatch = dispatch

            result = controller.initial_readiness({
                "provider_id": "test-host", "bridge_source": "test",
            })
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["completed_engineers"], 35)
            self.assertEqual(len({x["runtime_session_id"] for x in result["sessions"]}), 35)
            receipt = json.loads(Path(result["receipt_path"]).read_text(encoding="utf-8"))
            self.assertEqual(receipt["status"], "PASS")
            self.assertEqual(receipt["engineer_count"], 35)

    def test_initial_readiness_fails_closed_when_host_bridge_is_missing(self):
        with tempfile.TemporaryDirectory() as temp:
            result = AutonomousGovernanceController(temp).initial_readiness({})
            self.assertEqual(result["status"], "BLOCKED")
            self.assertEqual(result["completed_engineers"], 0)
            self.assertIn("host_adapter", " ".join(result["limitations"]))


if __name__ == "__main__":
    unittest.main()
