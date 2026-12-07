import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SERVER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVER_DIR))
import server


class MCPServerTests(unittest.TestCase):
    def test_framework_status_requires_fourteen_roles_and_entry_docs(self):
        result = server.framework_status()
        self.assertEqual(result["expected_engineer_count"], 14)
        self.assertEqual(result["engineer_count"], 14)
        self.assertEqual(result["status"], "PASS")

    def test_same_session_handoff_needs_evidence_but_not_subagent_id(self):
        result = server.record_engineer_handoff(
            "missing-task",
            "Architecture Engineer",
            "PASS",
            "Reviewed architecture in active Agent session",
            "artifact://architecture-review",
            execution_mode="same_session",
        )
        self.assertEqual(result["status"], "NOT FOUND")

    def test_unknown_engineer_is_not_resolved(self):
        self.assertIsNone(server._resolve_engineer("Imaginary Engineer"))

    def test_completion_gate_blocks_missing_verification_and_session(self):
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp)
            ledger_file = state_dir / "ledger.json"
            task = {
                "task_id": "test-task",
                "status": "IN_PROGRESS",
                "selected_engineers": ["Architecture Engineer"],
                "engineer_handoffs": {
                    "Architecture Engineer": {
                        "status": "PASS",
                        "summary": "Architecture reviewed",
                        "evidence": "artifact://handoff",
                    }
                },
                "required_gates": {"tests": True, "manual_qa": True},
                "verifications": {},
                "defects": [],
                "final_summary": None,
            }
            ledger_file.write_text(
                json.dumps({"schema_version": 1, "tasks": {"test-task": task}}),
                encoding="utf-8",
            )
            with patch.object(server, "STATE_DIR", state_dir), patch.object(
                server, "STATE_FILE", ledger_file
            ), patch.object(server, "LOCK_FILE", state_dir / "lock"):
                result = server.close_task(
                    "test-task",
                    True,
                    "artifact://acceptance",
                    "Done",
                )
            self.assertEqual(result["status"], "BLOCKED")
            self.assertIn(
                "provider_session_id_missing:Architecture Engineer",
                result["governance"]["blockers"],
            )
            self.assertIn(
                "required_gate_not_satisfied:tests:NOT RECORDED",
                result["governance"]["blockers"],
            )


if __name__ == "__main__":
    unittest.main()
