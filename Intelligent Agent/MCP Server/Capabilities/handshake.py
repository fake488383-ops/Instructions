"""Verify a real MCP-tool-to-Intelligent-Agent-runtime request/response."""
from pathlib import Path
import sys

AGENT_ROOT = Path(__file__).resolve().parents[2]
if str(AGENT_ROOT) not in sys.path:
    sys.path.insert(0, str(AGENT_ROOT))

from Runtime.agent_runtime import handshake  # noqa: E402


def perform_handshake(client: str = "mcp-client", protocol: str = "MCP") -> dict:
    return handshake(client=client, protocol=protocol)
