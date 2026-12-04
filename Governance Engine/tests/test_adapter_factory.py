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
