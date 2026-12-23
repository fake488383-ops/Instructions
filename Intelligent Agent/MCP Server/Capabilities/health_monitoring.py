"""Read-only health checks for the MCP bridge and runtime connection."""
from __future__ import annotations

from Capabilities.connection import connection_status


def health_snapshot() -> dict:
    """Report bridge/runtime availability without activating Engineers or doing work."""
    try:
        runtime = connection_status()
        bridge_available = runtime.get("mcp_bridge") == "AVAILABLE"
        runtime_reachable = bool(runtime.get("runtime"))
        checks = {
            "bridge": "HEALTHY" if bridge_available else "UNAVAILABLE",
            "runtime": "HEALTHY" if runtime_reachable else "UNKNOWN",
            "engineer_activation": "NOT_STARTED",
        }
        healthy = bridge_available and runtime_reachable
        return {
            "healthy": healthy,
            "status": "HEALTHY" if healthy else "DEGRADED",
            "checks": checks,
            "engineers_activated": 0,
            "side_effects": False,
        }
    except Exception as error:
        return {
            "healthy": False,
            "status": "DEGRADED",
            "checks": {"bridge": "AVAILABLE", "runtime": "ERROR"},
            "error_type": type(error).__name__,
            "engineer_activation": "NOT_STARTED",
            "engineers_activated": 0,
            "side_effects": False,
        }
