from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AGENTS = ROOT / "AGENTS.md"
AGENT_DIR = ROOT / "Intelligent Agent"


def _run_opencode(
    opencode: str, args: list[str], cwd: Path, timeout: int = 90
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["NO_COLOR"] = "1"
    inline_config = env.get("INTELLIGENT_AGENT_OPENCODE_CONFIG_CONTENT")
    if inline_config:
        env["OPENCODE_CONFIG_CONTENT"] = inline_config
    command = (
        [os.environ.get("ComSpec", "cmd.exe"), "/d", "/c", opencode, *args]
        if os.name == "nt"
        else [opencode, *args]
    )
    started = time.monotonic()
    try:
        return subprocess.run(
            command,
            cwd=cwd,
            env=env,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    finally:
        print(f"OpenCode command duration: {time.monotonic() - started:.1f}s")


def test_opencode_cli_connects_to_intelligent_agent_mcp_server() -> None:
    """Verify OpenCode v2 discovers and starts the real MCP server."""
    assert AGENTS.is_file(), "Protected AGENTS.md is missing."
    assert (AGENT_DIR / "MCP Server" / "CONNECT.md").is_file(), (
        "MCP connection guide is missing."
    )
    assert (AGENT_DIR / "MCP Server" / "server.py").is_file(), (
        "MCP server is missing."
    )

    opencode = shutil.which("opencode.cmd") or shutil.which("opencode")
    assert opencode, "OpenCode CLI executable was not found on PATH."

    with tempfile.TemporaryDirectory(prefix="opencode-mcp-live-") as temp_dir:
        workspace = Path(temp_dir)
        shutil.copy2(AGENTS, workspace / "AGENTS.md")
        shutil.copytree(AGENT_DIR, workspace / "Intelligent Agent")
        workspace_server = (
            workspace / "Intelligent Agent" / "MCP Server" / "server.py"
        )

        # OpenCode v2 nests MCP registrations under mcp.servers and uses
        # disabled=false; the v1 mcp.<name>/enabled schema is not v2 config.
        config = {
            "$schema": "https://opencode.ai/config.json",
            "mcp": {
                "servers": {
                    "intelligent-agent": {
                        "type": "local",
                        "command": [
                            str(Path(os.sys.executable).resolve()),
                            str(workspace_server),
                        ],
                        "cwd": str(workspace),
                        "disabled": False,
                        "timeout": 30000,
                    }
                }
            },
        }
        # OpenCode discovers project configuration from the detected project
        # root. A plain temporary directory is not a project; initialize an
        # isolated Git workspace so the CLI resolves opencode.json reliably.
        git_init = subprocess.run(
            ["git", "init", "--quiet", str(workspace)],
            text=True,
            capture_output=True,
            timeout=30,
            check=False,
        )
        assert git_init.returncode == 0, (
            f"Could not initialize isolated OpenCode project: {git_init.stderr}"
        )

        config_file = workspace / "opencode.json"
        config_file.write_text(
            json.dumps(config, indent=2) + "\n", encoding="utf-8"
        )

        loaded = json.loads(config_file.read_text(encoding="utf-8"))
        entry = loaded["mcp"]["servers"]["intelligent-agent"]
        assert entry["type"] == "local"
        assert entry["disabled"] is False
        assert entry["command"][1] == str(workspace_server)
        assert entry["cwd"] == str(workspace)

        listing = _run_opencode(
            opencode, ["mcp", "list"], workspace, timeout=120
        )
        output = (listing.stdout or "") + "\n" + (listing.stderr or "")
        print("=== OPENCODE MCP CLIENT CONNECTION ===")
        print(output[-12000:])
        assert listing.returncode == 0, (
            f"OpenCode MCP listing failed with exit code {listing.returncode}."
        )
        assert "intelligent-agent" in output.lower(), (
            "OpenCode did not load the intelligent-agent MCP registration."
        )
        assert "connected" in output.lower(), (
            "OpenCode did not establish the intelligent-agent MCP connection."
        )
