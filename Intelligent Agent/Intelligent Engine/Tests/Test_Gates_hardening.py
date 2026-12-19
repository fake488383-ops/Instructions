"""Regression tests for independent Engine evidence gates."""
from __future__ import annotations

import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

RUNTIME_ROOT = Path(__file__).resolve().parents[1] / "Runtime"
sys.path.insert(0, str(RUNTIME_ROOT))
from Gates import ALL_ENGINEERS, evaluate_engineering_gate


def _decisions():
    return {
        role: {
            "decision": "NO_ACTION_REQUIRED",
            "summary": f"{role} reviewed the task and found no implementation work.",
            "evidence": f"Domain assessment evidence for {role}.",
        }
        for role in ALL_ENGINEERS
    }


def _receipts(attested=False):
    now = datetime.now(timezone.utc)
    return {
        role: {
            "worker_id": f"worker-{index}",
            "execution_id": f"execution-{index}",
            "dispatch_session_id": "cohort-session",
            "started_at": (now - timedelta(minutes=5)).isoformat(),
            "completed_at": now.isoformat(),
            "evidence_ref": f"receipt:{index}",
            **({"verification_status": "VERIFIED_BY_TRUSTED_ADAPTER"} if attested else {}),
        }
        for index, role in enumerate(ALL_ENGINEERS)
    }


class EngineGateHardeningTests(unittest.TestCase):
    def test_self_asserted_dispatch_metadata_is_rejected(self):
        result = evaluate_engineering_gate({
            "task_id": "task-1",
            "assessment_decisions": _decisions(),
            "requested_implementation_engineers": [],
            "dispatch_receipts": _receipts(attested=False),
        })
        self.assertEqual(result["status"], "DISPATCH_RECEIPTS_INVALID")
        self.assertFalse(result["passed"])
        self.assertIn("verifier is not integrated", result["invalid_dispatch_receipts"][0])

    def test_engine_gate_rejects_empty_or_manifestless_ready_preflight(self):
        task = {
            "task_id": "task-preflight",
            "assessment_decisions": {
                **_decisions(),
                "Backend Engineer": {
                    "decision": "IMPLEMENT",
                    "summary": "Backend implementation is required.",
                    "evidence": "Backend task evidence.",
                },
            },
            "requested_implementation_engineers": ["Backend Engineer"],
            "dispatch_receipts": _receipts(attested=True),
            "domain_preflight": {
                "Backend Engineer": {
                    "status": "READY", "capabilities": {},
                    "permission_scopes": {}, "domain_permissions": {}, "host_tools": {},
                }
            },
        }
        result = evaluate_engineering_gate(task, dispatch_receipt_verifier=lambda _: True)
        self.assertEqual(result["status"], "PREFLIGHT_BLOCKED")
        self.assertFalse(result["passed"])

    def test_agent_assignment_request_is_the_input_to_independent_gate(self):
        result = evaluate_engineering_gate({
            "task_id": "task-2",
            "assessment_decisions": _decisions(),
            "requested_implementation_engineers": ["Backend Engineer"],
            "dispatch_receipts": {},
        })
        self.assertEqual(result["status"], "ASSESSMENT_INVALID")
        self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()
