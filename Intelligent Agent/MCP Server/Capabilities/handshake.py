"""Verify a real MCP-tool-to-Intelligent-Agent-runtime request/response."""
from pathlib import Path
import sys
AGENT_ROOT = Path(__file__).resolve().parents[2]
if str(AGENT_ROOT) not in sys.path:
    sys.path.insert(0, str(AGENT_ROOT))
from Runtime.agent_runtime import handshake  # noqa: E402

def perform_handshake(client: str = "mcp-client", protocol: str = "MCP") -> dict:
    if not isinstance(client, str) or not client.strip():
        raise ValueError("client must be a non-empty string")
    if not isinstance(protocol, str) or not protocol.strip():
        raise ValueError("protocol must be a non-empty string")
    result = handshake(client=client.strip(), protocol=protocol.strip())
    result["verification"] = "RUNTIME_REQUEST_RESPONSE"
    result["engineers_activated"] = 0
    return result
