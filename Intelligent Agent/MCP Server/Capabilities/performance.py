"""Measure lightweight local bridge capability overhead."""
from time import perf_counter
from .discovery import discover_server

def performance_snapshot() -> dict:
    started = perf_counter()
    info = discover_server()
    elapsed_ms = (perf_counter() - started) * 1000
    return {
        "measurement": "discovery_capability_execution",
        "duration_ms": round(elapsed_ms, 3),
        "server_entry_point_available": bool(info.get("entry_point")),
        "startup_time_measured": False,
        "note": "This measures this capability call only, not full MCP process startup or client latency.",
    }
