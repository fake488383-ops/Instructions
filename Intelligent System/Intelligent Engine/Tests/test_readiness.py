import importlib
import unittest


audit_module = importlib.import_module(
    "Intelligent System.Intelligent Engine.Readiness.audit"
)


class ReadinessAuditTests(unittest.TestCase):
    def test_audit_does_not_claim_external_connections(self):
        result = audit_module.run_readiness_audit(run_tests=False)
        self.assertEqual(result["status"], "PASS", result["failed_checks"])
        self.assertFalse(result["development_ready"])
        self.assertEqual(
            result["external_verification"]["ide_agent_to_mcp_connection"],
            "NOT_VERIFIED_BY_LOCAL_AUDIT",
        )

    def test_audit_checks_all_engineer_runtime_profiles(self):
        result = audit_module.run_readiness_audit(run_tests=False)
        profile_check = next(
            item for item in result["checks"]
            if item["name"] == "engineer_profile_integrity"
        )
        self.assertEqual(profile_check["status"], "PASS", profile_check["details"])
        self.assertIn("All 25 Engineer profiles", profile_check["details"])

    def test_audit_reports_local_checks(self):
        result = audit_module.run_readiness_audit(run_tests=False)
        names = {item["name"] for item in result["checks"]}
        self.assertIn("engine_structure", names)
        self.assertIn("canonical_engineer_sequence", names)
        self.assertIn("mcp_server_entrypoint", names)


if __name__ == "__main__":
    unittest.main()
