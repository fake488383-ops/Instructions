"""Backward-compatible entry point for the canonical Intelligent System MCP server."""
from pathlib import Path
import runpy

canonical_server = Path(__file__).resolve().parent / "Core Configuration" / "server.py"
if not canonical_server.is_file():
    raise FileNotFoundError(f"Canonical Intelligent System MCP server not found: {canonical_server}")

runpy.run_path(str(canonical_server), run_name="__main__")
