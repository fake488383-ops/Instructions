"""Tests for the portable bootstrap readiness gate."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "bootstrap.py"
SPEC = importlib.util.spec_from_file_location("agentic_ai_bootstrap", SCRIPT)
bootstrap = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bootstrap)


class BootstrapManifestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.adapters = self.root / "Governance Engine" / "Adapters" / "sample"
        self.adapters.mkdir(parents=True)
        self.logs = self.root / "Governance Engine" / "Logs"
        self.logs.mkdir(parents=True)
        (self.adapters / "adapter.py").write_text("# verified adapter entrypoint\n", encoding="utf-8")
        (self.logs / "smoke.txt").write_text("test fixture only; not evidence of live provider execution\n", encoding="utf-8")
        self.manifest_path = self.adapters / "runtime_capabilities.json"

    def tearDown(self):
        self.temp.cleanup()

    def manifest(self):
        return {
            "schema_version": "1.0.0",
            "provider_id": "sample",
            "provider_version": "1.2.3",
            "adapter_entrypoint": "adapter.py",
            "execution": {"mode": "native-tools", "independent_sessions_supported": True},
            "capabilities": {
                "discover_runtime": True,
                "dispatch_real_agent_session": True,
                "retrieve_session_status": True,
                "retrieve_session_output": True,
            },
            "verification": {
                "verified_at": "test-only",
                "status": "PASS",
                "smoke_test": {
                    "status": "PASS",
                    "session_ids": ["test-session-a", "test-session-b"],
                    "outputs_retrieved": True,
                    "statuses_retrieved": True,
                },
                "evidence": ["Governance Engine/Logs/smoke.txt"],
            },
        }

    def test_repository_package_manifest_validates_canonical_layout(self):
        result = bootstrap.validate_package_manifest(SCRIPT.parents[1])
        self.assertTrue(result["valid"], result["errors"])
        self.assertEqual(result["engineer_count"], 35)

    def test_new_adapter_manifest_is_valid_before_live_smoke_test(self):
        data = self.manifest()
        data["execution"]["independent_sessions_supported"] = False
        data["capabilities"] = {
            "discover_runtime": False,
            "dispatch_real_agent_session": False,
            "retrieve_session_status": False,
            "retrieve_session_output": False,
        }
        data["verification"] = {
            "verified_at": "NOT VERIFIED",
            "status": "NOT RUN",
            "smoke_test": {
                "status": "NOT RUN",
                "session_ids": [],
                "outputs_retrieved": False,
                "statuses_retrieved": False,
            },
            "evidence": [],
        }
        self.manifest_path.write_text(json.dumps(data), encoding="utf-8")
        result = bootstrap.validate_adapter_manifest(self.manifest_path, self.root)
        self.assertTrue(result["valid"], result["errors"])
        self.assertFalse(result["runtime_verified"])

    def test_valid_manifest_is_structurally_valid_but_not_runtime_verified(self):
        self.manifest_path.write_text(json.dumps(self.manifest()), encoding="utf-8")
        result = bootstrap.validate_adapter_manifest(self.manifest_path, self.root)
        self.assertTrue(result["valid"], result["errors"])
        self.assertFalse(result["runtime_verified"])
        self.assertIn("manifest_structure_only", result["verification_scope"])

    def test_single_session_does_not_prove_independent_dispatch(self):
        data = self.manifest()
        data["verification"]["smoke_test"]["session_ids"] = ["only-one"]
        self.manifest_path.write_text(json.dumps(data), encoding="utf-8")
        result = bootstrap.validate_adapter_manifest(self.manifest_path, self.root)
        self.assertFalse(result["valid"])

    def test_missing_output_retrieval_does_not_pass(self):
        data = self.manifest()
        data["verification"]["smoke_test"]["outputs_retrieved"] = False
        self.manifest_path.write_text(json.dumps(data), encoding="utf-8")
        result = bootstrap.validate_adapter_manifest(self.manifest_path, self.root)
        self.assertFalse(result["valid"])

    def test_evidence_cannot_escape_workspace(self):
        data = self.manifest()
        data["verification"]["evidence"] = ["../../outside.txt"]
        self.manifest_path.write_text(json.dumps(data), encoding="utf-8")
        result = bootstrap.validate_adapter_manifest(self.manifest_path, self.root)
        self.assertFalse(result["valid"])

    def test_missing_evidence_does_not_pass(self):
        data = self.manifest()
        data["verification"]["evidence"] = ["Governance Engine/Logs/missing.txt"]
        self.manifest_path.write_text(json.dumps(data), encoding="utf-8")
        result = bootstrap.validate_adapter_manifest(self.manifest_path, self.root)
        self.assertFalse(result["valid"])


if __name__ == "__main__":
    unittest.main()
