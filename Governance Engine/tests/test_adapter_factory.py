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
