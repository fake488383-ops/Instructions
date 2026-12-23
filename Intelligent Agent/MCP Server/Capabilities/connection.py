"""Read actual in-process Intelligent Agent runtime status."""
from pathlib import Path
import sys
AGENT_ROOT = Path(__file__).resolve().parents[2]
if str(AGENT_ROOT) not in sys.path:
    sys.path.insert(0, str(AGENT_ROOT))
from Runtime.agent_runtime import status  # noqa: E402

def connection_status() -> dict:
    runtime = status()
    return {
        "mcp_bridge": "RESPONDING",
        "runtime": runtime.get("runtime"),
        "runtime_version": runtime.get("version"),
        "runtime_state": runtime.get("state"),
        "brain_available": runtime.get("brain_available", False),
        "engineer_activation": "NOT_STARTED", "engineers_activated": 0,
        "engineers_required": runtime.get("engineers_required", 25),
        "runtime_status": runtime,
        "connection_verified": bool(runtime.get("runtime")) and runtime.get("state") == "READY",
    }
