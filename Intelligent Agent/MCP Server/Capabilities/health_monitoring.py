"""Perform read-only health checks, including a runtime round-trip probe."""
from Capabilities.connection import connection_status
from Capabilities.handshake import perform_handshake

def health_snapshot() -> dict:
    checks = {"mcp_tool_execution": "RESPONDING", "runtime_status": "UNKNOWN", "runtime_handshake": "UNKNOWN"}
    try:
        runtime = connection_status()
        checks["runtime_status"] = "HEALTHY" if runtime.get("connection_verified") else "DEGRADED"
        probe = perform_handshake(client="health-monitor", protocol="MCP")
        checks["runtime_handshake"] = "HEALTHY" if probe.get("success") else "FAILED"
        healthy = all(value in {"HEALTHY", "RESPONDING"} for value in checks.values())
        return {"healthy": healthy, "status": "HEALTHY" if healthy else "DEGRADED",
            "checks": checks, "runtime": runtime.get("runtime"),
            "engineer_activation": "NOT_STARTED", "engineers_activated": 0, "side_effects": False}
    except Exception as error:
        checks["runtime_handshake"] = "ERROR"
        return {"healthy": False, "status": "DEGRADED", "checks": checks,
            "error_type": type(error).__name__, "engineer_activation": "NOT_STARTED",
            "engineers_activated": 0, "side_effects": False}
