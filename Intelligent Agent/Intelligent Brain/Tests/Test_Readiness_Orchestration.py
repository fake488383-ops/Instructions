import importlib.util
import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "brain_readiness_under_test",
    Path(__file__).resolve().parents[1] / "Runtime" / "Brain.py",
)
brain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(brain)


class ReadinessOrchestrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        brain.RUNTIME_DIR = root / "Runtime"
        brain.DB_PATH = brain.RUNTIME_DIR / "readiness.sqlite3"

    def tearDown(self):
        self.tmp.cleanup()

    def test_startup_handoff_is_idempotent(self):
        first = brain.ensure_readiness_plan()
        second = brain.ensure_readiness_plan()
        self.assertTrue(first["created"])
        self.assertFalse(second["created"])
        self.assertEqual(first["run_id"], second["run_id"])
        self.assertEqual(second["execution_mode"], "RESUME_EXISTING")

    def test_independent_checks_are_dispatched_as_parallel_wave(self):
        brain.ensure_readiness_plan()
        first_wave = brain.readiness_next()
        self.assertEqual(first_wave["dispatch_mode"], "PARALLEL_WAVE")
        self.assertEqual([item["check_id"] for item in first_wave["actions"]], ["mcp_live_connection"])

        result = brain.record_runtime_check(
            "mcp_live_connection",
            "PASS",
            {
                "summary": "Live MCP handshake and Brain invocation verified.",
                "artifacts": ["artifacts/mcp-handshake.log"],
                "host_execution": {
                    "executor": "Kilo Code",
                    "session_id": "test-session",
                    "commands": ["MCP initialize", "MCP tools/list", "intelligent_brain_status"],
                    "artifacts": ["artifacts/mcp-handshake.log"],
                },
                "details": {
                    "mcp_handshake": {
                        "transport": "stdio",
                        "protocol_version": "2024-11-05",
                        "session_id": "test-session",
                        "initialized": True,
                        "tools_list_verified": True,
                        "tool_invocation_verified": True,
                        "evidence": ["artifacts/mcp-handshake.log"],
                    }
                },
            },
        )
        self.assertEqual(result["check_status"], "PASS")

        second_wave = brain.readiness_next()
        action_ids = {item["check_id"] for item in second_wave["actions"]}
        self.assertEqual(action_ids, {"workspace_environment", "brain_runtime"})
        self.assertEqual(second_wave["action_count"], 2)

        still_running = brain.readiness_next()
        self.assertEqual(still_running["status"], "ACTIONS_IN_PROGRESS")
        self.assertEqual(set(still_running["in_flight_checks"]), action_ids)


    def test_missing_attempts_are_migrated_and_persisted_before_use(self):
        brain.readiness_plan()
        with brain.connect() as db:
            row = db.execute(
                "SELECT state_json FROM readiness_runs WHERE run_id='ACTIVE'"
            ).fetchone()
            state = json.loads(row["state_json"])
            state["checks"][0].pop("attempts")
            raw = json.dumps(state)
            db.execute(
                "UPDATE readiness_runs SET state_json=? WHERE run_id IN (?, 'ACTIVE')",
                (raw, state["run_id"]),
            )

        status = brain.readiness_status()
        self.assertEqual(status["status"], "IN_PROGRESS")
        self.assertEqual(status["checks"][0]["attempts"], [])
        self.assertTrue(any(
            event.get("event") == "READINESS_STATE_SCHEMA_MIGRATED"
            for event in status["history"]
        ))

    def test_malformed_attempts_fail_safely_without_overwriting_state(self):
        brain.readiness_plan()
        with brain.connect() as db:
            row = db.execute(
                "SELECT state_json FROM readiness_runs WHERE run_id='ACTIVE'"
            ).fetchone()
            state = json.loads(row["state_json"])
            state["checks"][0]["attempts"] = "corrupt"
            raw = json.dumps(state)
            db.execute(
                "UPDATE readiness_runs SET state_json=? WHERE run_id IN (?, 'ACTIVE')",
                (raw, state["run_id"]),
            )

        with self.assertRaisesRegex(ValueError, "attempts.*must be a list"):
            brain.readiness_status()
        with brain.connect() as db:
            row = db.execute(
                "SELECT state_json FROM readiness_runs WHERE run_id='ACTIVE'"
            ).fetchone()
            persisted = json.loads(row["state_json"])
        self.assertEqual(persisted["checks"][0]["attempts"], "corrupt")


    def test_brain_evolution_accepts_canonical_nested_evidence_metadata(self):
        brain.readiness_plan()
        with brain.connect() as db:
            state = brain._active_readiness(db)
            state["dispatched"] = ["brain_autonomous_evolution"]
            brain._save_readiness(db, state)

        result = brain.record_runtime_check(
            "brain_autonomous_evolution",
            "PASS",
            {
                "summary": "Autonomous Evolution manager and dry-run probe verified.",
                "artifacts": ["artifacts/evolution-probe.log"],
                "details": {
                    "evolution_manager_status": "AVAILABLE",
                    "test_suite_status": "PASS",
                    "evolution_mcp_tools_verified": True,
                    "brain_evolution_probe": {
                        "status": "PASS",
                        "method": "Non-persistent discovery and proposal dry run",
                        "evidence": ["artifacts/evolution-probe.log"],
                        "persistent_changes": [],
                    },
                },
            },
        )
        self.assertEqual(result["check_status"], "PASS")

    def test_mcp_pass_requires_real_client_handshake_evidence(self):
        brain.readiness_plan()
        brain.readiness_next()
        with self.assertRaisesRegex(ValueError, "mcp_handshake"):
            brain.record_runtime_check(
                "mcp_live_connection",
                "PASS",
                {
                    "summary": "A local Brain API call succeeded, but no MCP handshake was performed.",
                    "artifacts": ["artifacts/local-api.log"],
                    "host_execution": {
                        "executor": "Kilo Code",
                        "session_id": "local-api-session",
                        "commands": ["HTTP GET /health"],
                        "artifacts": ["artifacts/local-api.log"],
                    },
                },
            )

    def test_concurrent_duplicate_submissions_cannot_overwrite_pass(self):
        brain.readiness_plan()
        brain.readiness_next()
        evidence = {
            "summary": "Concurrent MCP handshake verification.",
            "artifacts": ["artifacts/mcp-handshake.log"],
            "host_execution": {
                "executor": "Kilo Code",
                "session_id": "concurrent-session",
                "commands": ["MCP initialize", "MCP tools/list", "intelligent_brain_status"],
                "artifacts": ["artifacts/mcp-handshake.log"],
            },
            "details": {
                "mcp_handshake": {
                    "transport": "stdio",
                    "protocol_version": "2024-11-05",
                    "session_id": "concurrent-session",
                    "initialized": True,
                    "tools_list_verified": True,
                    "tool_invocation_verified": True,
                    "evidence": ["artifacts/mcp-handshake.log"],
                }
            },
        }

        def submit():
            try:
                return brain.record_runtime_check("mcp_live_connection", "PASS", evidence)
            except ValueError as exc:
                return str(exc)

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _: submit(), range(2)))
        self.assertEqual(sum(isinstance(item, dict) for item in results), 1)
        self.assertEqual(sum(isinstance(item, str) for item in results), 1)
        final = brain.readiness_status()
        first = next(item for item in final["checks"] if item["id"] == "mcp_live_connection")
        self.assertEqual(first["status"], "PASS")
        self.assertEqual(len(first["attempts"]), 1)

    def test_profile_cache_requires_exact_revision_and_environment(self):
        brain.readiness_plan()
        evidence = {
            "summary": "Exact 25-profile inventory verified.",
            "artifacts": ["artifacts/engineer-profiles.json"],
            "engineer_profiles": list(brain.ENGINEERS),
        }
        source_revision = "a" * 40
        environment_fingerprint = "b" * 64
        cache_key = source_revision + ":" + environment_fingerprint + ":engineer_profiles"
        with brain.connect() as db:
            state = brain._active_readiness(db)
            state["dispatched"] = ["engineer_profiles"]
            brain._save_readiness(db, state)
            db.execute(
                "INSERT INTO readiness_cache VALUES (?,?,?,?,?,?)",
                (cache_key, "engineer_profiles", source_revision,
                 environment_fingerprint, __import__("json").dumps(evidence), brain.now()),
            )
        hit = brain.reuse_readiness_cache(
            "engineer_profiles", source_revision, environment_fingerprint
        )
        self.assertEqual(hit["cache_status"], "CACHE_HIT")
        self.assertEqual(hit["check_status"], "PASS")

        miss = brain.reuse_readiness_cache(
            "engineer_profiles", source_revision, "c" * 64
        )
        self.assertEqual(miss["status"], "CACHE_MISS")

    def test_geospatial_folder_alias_resolves_to_canonical_identity(self):
        self.assertEqual(
            brain.canonical_engineer_name("Geospatial Systems Engineer"),
            "Geospatial Engineer",
        )
        self.assertEqual(
            brain.engineer_folder_path("Geospatial Engineer").name,
            "Geospatial Systems Engineer",
        )

    def test_evidence_schema_error_names_missing_field(self):
        brain.readiness_plan()
        brain.readiness_next()
        with self.assertRaisesRegex(ValueError, "artifacts"):
            brain.record_runtime_check(
                "mcp_live_connection",
                "FAIL",
                {"summary": "Evidence intentionally incomplete."},
            )


if __name__ == "__main__":
    unittest.main()
