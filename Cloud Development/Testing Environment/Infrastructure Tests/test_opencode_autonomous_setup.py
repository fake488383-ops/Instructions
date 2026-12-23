from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
AGENTS = ROOT / "AGENTS.md"
AGENT_DIR = ROOT / "Intelligent Agent"
ENABLE_FLAG = "INTELLIGENT_AGENT_ENABLE_AUTONOMOUS_TEST"


def _run(command: list[str], cwd: Path, timeout: int = 900) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["NO_COLOR"] = "1"
    invocation = (
        [os.environ.get("ComSpec", "cmd.exe"), "/d", "/c", *command]
        if os.name == "nt"
        else command
    )
    return subprocess.run(
        invocation,
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        timeout=timeout,
        check=False,
    )


@pytest.mark.skipif(
    os.environ.get(ENABLE_FLAG) != "1",
    reason=(
        f"Live LLM test is opt-in. Set {ENABLE_FLAG}=1 after "
        "connecting an OpenCode model (ChatGPT/OpenAI OAuth is supported)."
    ),
)
def test_ai_agent_autonomously_follows_agents_and_connects_mcp() -> None:
    """Run the real OpenCode agent loop; do not substitute CLI-only registration."""
    assert AGENTS.is_file(), "Protected AGENTS.md is missing."
    assert (AGENT_DIR / "MCP Server" / "CONNECT.md").is_file()
    assert (AGENT_DIR / "MCP Server" / "server.py").is_file()

    opencode = shutil.which("opencode.cmd") or shutil.which("opencode")
    assert opencode, "OpenCode CLI executable was not found on PATH."

    with tempfile.TemporaryDirectory(prefix="intelligent-agent-autonomous-") as temp:
        workspace = Path(temp)
        shutil.copy2(AGENTS, workspace / "AGENTS.md")
        shutil.copytree(AGENT_DIR, workspace / "Intelligent Agent")

        # Ensure the agent must create the MCP registration itself.
        assert not (workspace / "opencode.json").exists()
        assert not (workspace / "opencode.jsonc").exists()

        git = _run(["git", "init", "--quiet"], workspace, timeout=30)
        assert git.returncode == 0, f"Could not initialize isolated project: {git.stderr}"

        prompt = (
            "Follow AGENTS.md now. This is an autonomous MCP connection test only. "
            "Read the required MCP connection guide, identify this OpenCode client, "
            "create or update the project MCP configuration yourself without "
            "asking the user for configuration details, start/reload the MCP server, "
            "discover its tools, call intelligent_agent_status, then call "
            "intelligent_agent_handshake. Do not edit AGENTS.md or any product files. "
            "Do not activate Engineers. Do not claim success unless both real MCP "
            "tool calls succeed. In your final response include the exact line "
            "AUTONOMOUS_MCP_SETUP_RESULT=CONNECTED only after successful handshake; "
            "otherwise use AUTONOMOUS_MCP_SETUP_RESULT=FAILED and explain the stage."
        )
        run = _run(
            [opencode, "run", "--format", "json", "--auto", prompt],
            workspace,
            timeout=900,
        )
        output = (run.stdout or "") + "\n" + (run.stderr or "")
        print("=== REAL OPENCODE AGENT SESSION ===")
        print(output[-30000:])

        assert run.returncode == 0, (
            f"OpenCode agent session failed (exit {run.returncode}): {output[-6000:]}"
        )

        config = next(
            (p for p in (workspace / "opencode.json", workspace / "opencode.jsonc") if p.is_file()),
            None,
        )
        assert config is not None, (
            "The AI agent did not create a project OpenCode MCP configuration."
        )
        config_text = config.read_text(encoding="utf-8").lower()
        assert "intelligent-agent" in config_text, (
            "The AI agent's generated config does not register intelligent-agent."
        )

        lowered = output.lower()
        assert "intelligent_agent_status" in lowered, (
            "No actual intelligent_agent_status tool invocation was visible."
        )
        assert "intelligent_agent_handshake" in lowered, (
            "No actual intelligent_agent_handshake tool invocation was visible."
        )
        assert "runtime_request_response" in lowered, (
            "The handshake response did not confirm a runtime request/response."
        )
        assert "autonomous_mcp_setup_result=connected" in lowered, (
            "The AI agent did not report CONNECTED after the handshake."
        )
