"""Vendor-neutral gateway registry for compatible IDE AI agents.

Concrete host adapters are supplied by the connected IDE/MCP host. This module
validates and routes the common contract; it does not pretend to launch or
control an agent when no real host adapter is bound.
"""
from __future__ import annotations

from threading import RLock
import time
from typing import Any

REQUIRED_METHODS = ("assess", "execute", "run_qa")
OPTIONAL_METHODS = ("evaluate_system", "discover_tools", "install_tool", "recover", "rollback", "health_check", "reconnect")


class GatewayRegistry:
    """Register and select connected AgentGateway adapters by client identity."""

    def __init__(self, *, max_reconnect_attempts: int = 2, reconnect_delay_seconds: float = 0.25):
        self._gateways: dict[str, Any] = {}
        self._lock = RLock()
        self.max_reconnect_attempts = max(0, int(max_reconnect_attempts))
        self.reconnect_delay_seconds = max(0.0, float(reconnect_delay_seconds))

    def _resolve_gateway(self, gateway: Any):
        """Return a healthy gateway, attempting bounded adapter reconnect when supported."""
        health_check = getattr(gateway, "health_check", None)
        if not callable(health_check):
            return gateway
        try:
            if health_check() is True:
                return gateway
        except Exception:
            pass
        reconnect = getattr(gateway, "reconnect", None)
        if not callable(reconnect):
            return None
        for attempt in range(self.max_reconnect_attempts):
            try:
                outcome = reconnect()
                reconnect_ok = outcome is True or (
                    isinstance(outcome, dict)
                    and str(outcome.get("status", "")).upper()
                    in {"CONNECTED", "RECONNECTED", "READY", "PASS"}
                )
                if reconnect_ok and health_check() is True:
                    return gateway
            except Exception:
                pass
            if self.reconnect_delay_seconds and attempt + 1 < self.max_reconnect_attempts:
                time.sleep(self.reconnect_delay_seconds * (2 ** attempt))
        return None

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
                return self._resolve_gateway(record["gateway"]) if record else None
            if len(self._gateways) == 1:
                return self._resolve_gateway(next(iter(self._gateways.values()))["gateway"])
            return None

    def describe(self, client_id: str | None = None) -> dict:
        with self._lock:
            records = list(self._gateways.values())
            if client_id is not None:
                key = str(client_id).strip().casefold()
                records = [item for item in records if item["client_id"].casefold() == key]
            agents = []
            for item in records:
                gateway = item["gateway"]
                health_check = getattr(gateway, "health_check", None)
                if not callable(health_check):
                    health = "UNVERIFIED"
                else:
                    try:
                        health = "HEALTHY" if health_check() is True else "DEGRADED"
                    except Exception:
                        health = "DEGRADED"
                agents.append({
                    "client_id": item["client_id"],
                    "transport": item["transport"],
                    "health": health,
                    "capabilities": dict(item["capabilities"]),
                })
            return {"status": "CONNECTED" if records else "NOT_CONNECTED",
                    "count": len(records), "agents": agents}


def validate_gateway(gateway: Any) -> dict:
    missing = [name for name in REQUIRED_METHODS if not callable(getattr(gateway, name, None))]
    return {"status": "PASS" if not missing else "BLOCKED",
            "missing_methods": missing,
            "capabilities": {name: callable(getattr(gateway, name, None))
                             for name in (*REQUIRED_METHODS, *OPTIONAL_METHODS)}}
