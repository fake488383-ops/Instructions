import importlib
import unittest

gateway_module = importlib.import_module("Intelligent System.Intelligent Engine.Execution.gateway")
GatewayRegistry = gateway_module.GatewayRegistry


class RecoverableGateway:
    def __init__(self):
        self.healthy = False
        self.reconnect_calls = 0

    def assess(self, role, task):
        return None

    def execute(self, item, task):
        return None

    def run_qa(self, role, task, execution):
        return None

    def health_check(self):
        return self.healthy

    def reconnect(self):
        self.reconnect_calls += 1
        self.healthy = True
        return {"status": "RECONNECTED"}


class UnrecoverableGateway(RecoverableGateway):
    def reconnect(self):
        self.reconnect_calls += 1
        return {"status": "FAILED"}


class GatewaySupervisorTests(unittest.TestCase):
    def test_gateway_reconnects_after_failed_health_check(self):
        gateway = RecoverableGateway()
        registry = GatewayRegistry(max_reconnect_attempts=2, reconnect_delay_seconds=0)
        registry.register("test-agent", gateway, "mcp")
        self.assertIs(registry.get("test-agent"), gateway)
        self.assertEqual(gateway.reconnect_calls, 1)
        self.assertEqual(registry.describe("test-agent")["agents"][0]["health"], "HEALTHY")

    def test_gateway_stays_unavailable_after_bounded_reconnect_failure(self):
        gateway = UnrecoverableGateway()
        registry = GatewayRegistry(max_reconnect_attempts=2, reconnect_delay_seconds=0)
        registry.register("test-agent", gateway, "mcp")
        self.assertIsNone(registry.get("test-agent"))
        self.assertEqual(gateway.reconnect_calls, 2)

    def test_legacy_gateway_without_health_contract_remains_compatible(self):
        class LegacyGateway:
            def assess(self, role, task): return None
            def execute(self, item, task): return None
            def run_qa(self, role, task, execution): return None
        gateway = LegacyGateway()
        registry = GatewayRegistry()
        registry.register("legacy", gateway)
        self.assertIs(registry.get("legacy"), gateway)
        self.assertEqual(registry.describe("legacy")["agents"][0]["health"], "UNVERIFIED")


if __name__ == "__main__":
    unittest.main()
