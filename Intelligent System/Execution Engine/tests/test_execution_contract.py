import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from execution_contract import build_execution_contract


class ExecutionContractTests(unittest.TestCase):
    def test_defaults_to_active_agent_without_native_dispatch_proof(self):
        contract = build_execution_contract({"status": "READY_FOR_AGENT_REVIEW", "work_packets": []})
        self.assertEqual(contract["dispatch_mode"], "ACTIVE_AGENT_COORDINATION")
        self.assertFalse(contract["native_subagents_verified"])

    def test_uses_native_dispatch_only_when_explicitly_verified(self):
        contract = build_execution_contract(
            {"status": "READY_FOR_AGENT_REVIEW", "work_packets": []},
            {"native_subagents": True},
        )
        self.assertEqual(contract["dispatch_mode"], "HOST_NATIVE_SUBAGENTS_VERIFIED")


if __name__ == "__main__":
    unittest.main()
