"""Regression tests for independent Engine evidence gates."""
from __future__ import annotations

import sys
import unittest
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


class EngineGateHardeningTests(unittest.TestCase):
    def test_native_subagent_assessments_pass_without_unavailable_dispatch_metadata(self):
        result = evaluate_engineering_gate({
            "task_id": "task-1",
            "assessment_decisions": _decisions(),
            "requested_implementation_engineers": [],
        })
        self.assertEqual(result["status"], "PASS")
        self.assertTrue(result["passed"])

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
            "domain_preflight": {
                "Backend Engineer": {
                    "status": "READY", "capabilities": {},
                    "permission_scopes": {}, "domain_permissions": {}, "host_tools": {},
                }
            },
        }
        result = evaluate_engineering_gate(task)
        self.assertEqual(result["status"], "PREFLIGHT_BLOCKED")
        self.assertFalse(result["passed"])

    def test_malformed_implementation_selection_fails_closed_without_exception(self):
        result = evaluate_engineering_gate({
            "task_id": "task-malformed-selection",
            "assessment_decisions": _decisions(),
            "requested_implementation_engineers": None,
        })
        self.assertEqual(result["status"], "ASSESSMENT_INVALID")
        self.assertFalse(result["passed"])
        self.assertTrue(any("must be a list" in item["reason"] for item in result["assignment_errors"]))

    def test_agent_assignment_request_is_the_input_to_independent_gate(self):
        result = evaluate_engineering_gate({
            "task_id": "task-2",
            "assessment_decisions": _decisions(),
            "requested_implementation_engineers": ["Backend Engineer"],
        })
        self.assertEqual(result["status"], "ASSESSMENT_INVALID")
        self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()
