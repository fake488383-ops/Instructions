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
    explicit_config = env.get("INTELLIGENT_AGENT_OPENCODE_CONFIG")
    if explicit_config:
        env["OPENCODE_CONFIG"] = explicit_config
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
    """Verify OpenCode's real MCP client without depending on LLM-generated setup."""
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

        # Generate deterministic client configuration in the isolated test
        # workspace. An LLM must not be responsible for writing test fixtures.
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
                    }
                }
            },
        }
        # Point OpenCode directly at this isolated project config. This avoids
        # relying on implicit project discovery in a temporary Windows path.
        config_file = workspace / "opencode.json"
        config_file.write_text(
            json.dumps(config, indent=2) + "\n", encoding="utf-8"
        )

        # Confirm the generated config is valid and points only to the isolated
        # server copy, not to a machine-specific or repository-root path.
        loaded = json.loads(config_file.read_text(encoding="utf-8"))
        entry = loaded["mcp"]["servers"]["intelligent-agent"]
        assert entry["type"] == "local"
        assert entry["disabled"] is False
        assert entry["command"][1] == str(workspace_server)
        assert entry["cwd"] == str(workspace)

        os.environ["INTELLIGENT_AGENT_OPENCODE_CONFIG"] = str(config_file)
        try:
            listing = _run_opencode(
                opencode, ["mcp", "list"], workspace, timeout=120
            )
        finally:
            os.environ.pop("INTELLIGENT_AGENT_OPENCODE_CONFIG", None)
        output = (listing.stdout or "") + "\n" + (listing.stderr or "")
        print("=== OPENCODE MCP CLIENT CONNECTION ===")
        print(output[-12000:])
        assert listing.returncode == 0, (
            f"OpenCode MCP listing failed with exit code {listing.returncode}."
        )
        assert "intelligent-agent" in output.lower(), (
            "OpenCode did not list the intelligent-agent MCP server."
        )
        assert "connected" in output.lower(), (
            "OpenCode did not report intelligent-agent as connected."
        )
