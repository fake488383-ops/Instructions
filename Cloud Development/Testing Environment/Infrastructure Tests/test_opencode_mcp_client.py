from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SERVER = ROOT / "Intelligent Agent" / "MCP Server" / "server.py"
SERVER_NAME = "intelligent-agent"


def test_real_opencode_cli_connects_to_intelligent_agent_mcp() -> None:
    assert SERVER.is_file(), f"MCP server missing: {SERVER}"

    opencode = shutil.which("opencode.cmd") or shutil.which("opencode")
    assert opencode, "OpenCode CLI executable was not found on PATH."

    config = {
        "$schema": "https://opencode.ai/config.json",
        "mcp": {
            "servers": {
                SERVER_NAME: {
                    "type": "local",
                    "command": [sys.executable, str(SERVER)],
                    "cwd": str(ROOT),
                    "timeout": 30000,\n                    "protocol": "legacy",\n                    "codemode": False,
                }
            }
        },
    }

    with tempfile.TemporaryDirectory(prefix="opencode-mcp-ci-") as temp_dir:
        workspace = Path(temp_dir)
        (workspace / "opencode.jsonc").write_text(
            json.dumps(config, indent=2), encoding="utf-8"
        )

        env = os.environ.copy()
        env["NO_COLOR"] = "1"
        if os.name == "nt":
            command = [
                os.environ.get("ComSpec", "cmd.exe"),
                "/d",
                "/c",
                opencode,
                "mcp",
                "list",
            ]
        else:
            command = [opencode, "mcp", "list"]

        result = subprocess.run(
            command,
            cwd=workspace,
            env=env,
            text=True,
            capture_output=True,
            timeout=120,
            check=False,
        )

        output = (result.stdout or "") + "\\n" + (result.stderr or "")
        print(output)

        assert result.returncode == 0, (
            f"OpenCode MCP listing failed with exit code {result.returncode}"
        )
        lowered = output.lower()
        assert SERVER_NAME in lowered, "OpenCode did not list intelligent-agent."
        assert "connected" in lowered, (
            "OpenCode did not report the Intelligent Agent MCP server as connected."
        )
        assert "failed" not in lowered, "OpenCode reported an MCP connection failure."
