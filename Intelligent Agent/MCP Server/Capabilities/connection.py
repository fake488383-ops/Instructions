"""Read connection target runtime status without activating Engineers."""
from pathlib import Path
import sys

AGENT_ROOT = Path(__file__).resolve().parents[2]
if str(AGENT_ROOT) not in sys.path:
    sys.path.insert(0, str(AGENT_ROOT))

from Runtime.agent_runtime import status  # noqa: E402


def connection_status() -> dict:
    result = status()
    result["mcp_bridge"] = "AVAILABLE"
    result["engineer_activation"] = "NOT_STARTED"
    result["engineers_activated"] = 0
    return result
