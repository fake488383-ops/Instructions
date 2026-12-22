"""Tests for hash-verified invocation of active Brain capabilities."""
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "Capability_Runtime.py"
SPEC = importlib.util.spec_from_file_location("brain_capability_runtime_test", MODULE_PATH)
runtime = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runtime)

class CapabilityRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        runtime.BRAIN_DIR = self.root
        runtime.REGISTRY_PATH = self.root / "Capabilities" / "Registry.json"
        self.source = self.root / "Autonomous Evolution" / "Capabilities" / "RuntimeTest.py"
        self.source.parent.mkdir(parents=True)
        self.source.write_text(
            'CAPABILITY = "RuntimeTest"\\nDOMAIN = "Intelligent Brain"\\ndef run(value):\\n    return {"value": value}\\n',
            encoding="utf-8"
        )
        self.digest = hashlib.sha256(self.source.read_bytes()).hexdigest()
        runtime.REGISTRY_PATH.parent.mkdir(parents=True)
        runtime.REGISTRY_PATH.write_text(json.dumps({
            "schema_version": 1, "managed_by": "Intelligent Brain",
            "capabilities": [{
                "name": "RuntimeTest", "module": "Autonomous Evolution/Capabilities/RuntimeTest.py",
                "version": "1.0.0", "entrypoint": "run", "test_command": "python -m unittest",
                "source_hash": self.digest, "status": "ACTIVE"
            }]
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_active_hash_verified_capability_runs(self):
        result = runtime.invoke("RuntimeTest", {"value": 7})
        self.assertEqual(result["status"], "EXECUTED")
        self.assertEqual(result["result"], {"value": 7})

    def test_modified_source_is_rejected(self):
        self.source.write_text(self.source.read_text(encoding="utf-8") + "# tampered\\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            runtime.invoke("RuntimeTest", {"value": 7})

if __name__ == "__main__":
    unittest.main()
