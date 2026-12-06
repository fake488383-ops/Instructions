import shutil
import sys
import tempfile
import unittest
from pathlib import Path

AGENT_DIR = Path(__file__).resolve().parents[1] / "Agent"
sys.path.insert(0, str(AGENT_DIR))

from adapter_factory import AdapterFactory, AdapterFactoryError


class AdapterFactoryTests(unittest.TestCase):
    def test_missing_provider_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            factory = AdapterFactory(temp)
            with self.assertRaises(AdapterFactoryError):
                factory.load("unknown-host")

    def test_discovery_is_not_connection(self):
        with tempfile.TemporaryDirectory() as temp:
            factory = AdapterFactory(temp)
            self.assertEqual(factory.discover(), [])


    def test_provider_relative_entrypoint_is_discovered_and_loaded(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            provider = root / "Governance Engine" / "Adapters" / "sample-host"
            provider.mkdir(parents=True)
            (provider / "adapter.py").write_text(
                "class Adapter:\n"
                "    def discover_runtime(self): return {'available': True, 'provider_id': 'sample-host'}\n"
                "    def report_runtime_version(self): return {'version': '1.0'}\n"
                "    def report_supported_agent_dispatch(self): return {'supported': True}\n"
                "    def dispatch_real_agent_session(self, role_id, work_item): return {'runtime_session_id': 'real-session'}\n"
                "    def retrieve_session_status(self, runtime_session_id): return {'state': 'COMPLETED'}\n"
                "    def retrieve_session_output(self, runtime_session_id): return {'output': 'verified'}\n"
                "def create_adapter(config): return Adapter()\n",
                encoding="utf-8",
            )
            (provider / "runtime_capabilities.json").write_text(
                '{"provider_id":"sample-host","adapter_entrypoint":"adapter.py"}',
                encoding="utf-8",
            )
            factory = AdapterFactory(root)
            discovered = factory.discover()
            self.assertEqual(len(discovered), 1)
            self.assertTrue(Path(discovered[0]["module_path"]).samefile(provider / "adapter.py"))
            adapter = factory.load("sample-host")
            self.assertTrue(factory.connect(adapter)["connected"])
            self.assertEqual(factory.dispatch(adapter, "qa", {"task": "check"})["runtime_session_id"], "real-session")

    def _copy_templates(self, root):
        source = Path(__file__).resolve().parents[1] / "Adapters" / "_template"
        target = root / "Governance Engine" / "Adapters" / "_template"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target)

    def _bridge_source(self):
        return (
            "class Bridge:\n"
            "    def discover_runtime(self): return {'available': True, 'provider_id': 'sample-host'}\n"
            "    def report_runtime_version(self): return {'version': '1.0'}\n"
            "    def report_supported_agent_dispatch(self): return {'supported': True}\n"
            "    def dispatch_real_agent_session(self, role_id, work_item): return {'runtime_session_id': 'session-1'}\n"
            "    def retrieve_session_status(self, runtime_session_id): return {'state': 'COMPLETED'}\n"
            "    def retrieve_session_output(self, runtime_session_id): return {'output': 'test-only'}\n"
            "def create_bridge(config): return Bridge()\n"
        )

    def test_ensure_adapter_creates_provider_folder_from_host_bridge(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._copy_templates(root)
            factory = AdapterFactory(root)
            result = factory.ensure_adapter(
                "sample-host",
                bridge_source=self._bridge_source(),
                provider_version="1.0",
                execution_mode="cli",
                capabilities={
                    "discover_runtime": True,
                    "dispatch_real_agent_session": True,
                    "retrieve_session_status": True,
                    "retrieve_session_output": True,
                },
                independent_sessions_supported=True,
            )
            provider = root / "Governance Engine" / "Adapters" / "sample-host"
            self.assertEqual(result["status"], "CREATED_NOT_CONNECTED")
            self.assertTrue((provider / "adapter.py").is_file())
            self.assertTrue((provider / "bridge.py").is_file())
            self.assertTrue((provider / "runtime_capabilities.json").is_file())
            self.assertEqual(factory.discover()[0]["provider_id"], "sample-host")
            self.assertTrue(factory.connect(factory.load("sample-host"))["connected"])

    def test_ensure_adapter_reuses_existing_provider_without_overwriting(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._copy_templates(root)
            factory = AdapterFactory(root)
            first = factory.ensure_adapter(
                "sample-host", bridge_source=self._bridge_source(),
                provider_version="1.0", execution_mode="cli",
            )
            bridge = root / "Governance Engine" / "Adapters" / "sample-host" / "bridge.py"
            original = bridge.read_text(encoding="utf-8")
            second = factory.ensure_adapter("sample-host")
            self.assertEqual(first["status"], "CREATED_NOT_CONNECTED")
            self.assertEqual(second["status"], "REUSED")
            self.assertEqual(bridge.read_text(encoding="utf-8"), original)

    def test_ensure_adapter_rejects_unsafe_provider_id_and_placeholder_bridge(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._copy_templates(root)
            factory = AdapterFactory(root)
            with self.assertRaises(AdapterFactoryError):
                factory.ensure_adapter(
                    "../escape", bridge_source=self._bridge_source(),
                    provider_version="1.0", execution_mode="cli",
                )
            with self.assertRaises(AdapterFactoryError):
                factory.ensure_adapter(
                    "sample-host", bridge_source="class Placeholder: pass",
                    provider_version="1.0", execution_mode="cli",
                )
            self.assertFalse((root / "Governance Engine" / "Adapters" / "sample-host").exists())

    def test_diagnose_provider_identifies_missing_bridge_and_safe_wrapper_repair(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._copy_templates(root)
            factory = AdapterFactory(root)
            factory.ensure_adapter(
                "sample-host", bridge_source=self._bridge_source(),
                provider_version="1.0", execution_mode="cli",
            )
            provider = root / "Governance Engine" / "Adapters" / "sample-host"
            wrapper = provider / "adapter.py"
            wrapper.unlink()
            diagnosis = factory.diagnose_provider("sample-host")
            self.assertEqual(diagnosis["stage"], "ADAPTER_ENTRYPOINT")
            repaired = factory.repair_generated_wrapper("sample-host")
            self.assertEqual(repaired["status"], "REPAIRED")
            self.assertTrue(wrapper.is_file())
            self.assertTrue((provider / "bridge.py").is_file())
            self.assertEqual(factory.diagnose_provider("sample-host")["status"], "VALID")

    def test_diagnose_missing_provider_does_not_claim_connection(self):
        with tempfile.TemporaryDirectory() as temp:
            factory = AdapterFactory(temp)
            diagnosis = factory.diagnose_provider("missing-host")
            self.assertEqual(diagnosis["stage"], "ADAPTER_DISCOVERY")
            self.assertEqual(diagnosis["status"], "MISSING")

    def test_rejects_module_outside_adapter_root(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            outside = root / "outside.py"
            outside.write_text("def create_adapter(config): return object()", encoding="utf-8")
            factory = AdapterFactory(root)
            with self.assertRaises(AdapterFactoryError):
                factory.load("outside", module_path=outside)


if __name__ == "__main__":
    unittest.main()
