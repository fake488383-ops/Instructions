"""Make the MCP Server package importable during pytest collection."""
import sys
from pathlib import Path

MCP_SERVER_ROOT = Path(__file__).resolve().parents[1]
if str(MCP_SERVER_ROOT) not in sys.path:
    sys.path.insert(0, str(MCP_SERVER_ROOT))
