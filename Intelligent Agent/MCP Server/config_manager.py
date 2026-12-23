"""Idempotently register the gateway in a standard JSON MCP config."""
from __future__ import annotations
import json
import os
from pathlib import Path


def register(config_path: str, server_path: str) -> dict:
    path = Path(config_path).expanduser()
    if not path.is_file():
        return {"status": "FAIL", "reason": "Config file does not exist; refusing to create an unknown host config."}
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return {"status": "FAIL", "reason": "Config is not plain JSON (it may be JSONC); left unchanged."}
    if not isinstance(config, dict):
        return {"status": "FAIL", "reason": "Unsupported config root; left unchanged."}

    mcp_config = config.setdefault("mcp", {})
    if not isinstance(mcp_config, dict):
        return {"status": "FAIL", "reason": "Top-level mcp setting is not an object; left unchanged."}
    servers = mcp_config.setdefault("servers", {})
    if not isinstance(servers, dict):
        return {"status": "FAIL", "reason": "mcp.servers is not an object; left unchanged."}

    servers["intelligent-agent"] = {
        "type": "stdio",
        "command": os.getenv("PYTHON_EXECUTABLE") or "python",
        "args": [str(Path(server_path).resolve())],
        "env": {"INTELLIGENT_AGENT_URL": os.getenv("INTELLIGENT_AGENT_URL", "")},
    }
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(config, indent=2) + "\\n", encoding="utf-8")
    temp.replace(path)
    return {"status": "PASS", "config": str(path), "entry": "mcp.servers.intelligent-agent"}
