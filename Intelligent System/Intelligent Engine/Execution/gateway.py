"""Vendor-neutral gateway registry for compatible IDE AI agents.

Concrete host adapters are supplied by the connected IDE/MCP host. This module
validates and routes the common contract; it does not pretend to launch or
control an agent when no real host adapter is bound.
"""
from __future__ import annotations

from threading import RLock
from typing import Any

REQUIRED_METHODS = ("assess", "execute", "run_qa")
OPTIONAL_METHODS = ("evaluate_system", "discover_tools", "install_tool", "recover", "rollback")


class GatewayRegistry:
    """Register and select connected AgentGateway adapters by client identity."""

    def __init__(self):
        self._gateways: dict[str, Any] = {}
        self._lock = RLock()

    def register(self, client_id: str, gateway: Any, transport: str = "unknown") -> dict:
        key = str(client_id).strip().casefold()
        if not key:
            raise ValueError("client_id is required")
        missing = [name for name in REQUIRED_METHODS if not callable(getattr(gateway, name, None))]
        if missing:
            raise TypeError("AgentGateway contract is incomplete: " + ", ".join(missing))
        record = {"client_id": str(client_id).strip(), "transport": str(transport).strip().lower(),
                  "gateway": gateway, "capabilities": {
                      name: callable(getattr(gateway, name, None))
                      for name in (*REQUIRED_METHODS, *OPTIONAL_METHODS)
                  }}
        with self._lock:
            self._gateways[key] = record
        return self.describe(client_id)

    def unregister(self, client_id: str) -> bool:
        with self._lock:
            return self._gateways.pop(str(client_id).strip().casefold(), None) is not None

    def get(self, client_id: str | None = None):
        with self._lock:
            if client_id is not None:
                record = self._gateways.get(str(client_id).strip().casefold())
                return record["gateway"] if record else None
            if len(self._gateways) == 1:
                return next(iter(self._gateways.values()))["gateway"]
            return None

    def describe(self, client_id: str | None = None) -> dict:
        with self._lock:
            records = list(self._gateways.values())
            if client_id is not None:
                key = str(client_id).strip().casefold()
                records = [item for item in records if item["client_id"].casefold() == key]
            return {"status": "CONNECTED" if records else "NOT_CONNECTED",
                    "count": len(records),
                    "agents": [{"client_id": item["client_id"], "transport": item["transport"],
                                "capabilities": dict(item["capabilities"])} for item in records]}


def validate_gateway(gateway: Any) -> dict:
    missing = [name for name in REQUIRED_METHODS if not callable(getattr(gateway, name, None))]
    return {"status": "PASS" if not missing else "BLOCKED",
            "missing_methods": missing,
            "capabilities": {name: callable(getattr(gateway, name, None))
                             for name in (*REQUIRED_METHODS, *OPTIONAL_METHODS)}}
