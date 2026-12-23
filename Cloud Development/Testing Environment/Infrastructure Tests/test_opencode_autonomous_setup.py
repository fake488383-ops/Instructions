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
    """Exercise setup and post-restart MCP verification with a real AI model."""
    assert AGENTS.is_file(), "Protected AGENTS.md is missing."
    assert (AGENT_DIR / "MCP Server" / "CONNECT.md").is_file()
    assert (AGENT_DIR / "MCP Server" / "server.py").is_file()

    opencode = shutil.which("opencode.cmd") or shutil.which("opencode")
    assert opencode, "OpenCode CLI executable was not found on PATH."
    model = os.environ.get("INTELLIGENT_AGENT_TEST_MODEL")
    model_args = ["--model", model] if model else []

    with tempfile.TemporaryDirectory(prefix="intelligent-agent-autonomous-") as temp:
        workspace = Path(temp)
        shutil.copy2(AGENTS, workspace / "AGENTS.md")
        shutil.copytree(AGENT_DIR, workspace / "Intelligent Agent")

        # The AI agent must create this project registration itself.
        assert not (workspace / "opencode.json").exists()
        assert not (workspace / "opencode.jsonc").exists()

        git = _run(["git", "init", "--quiet"], workspace, timeout=30)
        assert git.returncode == 0, f"Could not initialize isolated project: {git.stderr}"

        setup_prompt = (
            "Follow AGENTS.md now. This is an autonomous MCP setup test only. "
            "Read the required connection guide, identify this OpenCode client, "
            "resolve the Python and server paths, and create the project MCP "
            "configuration yourself. Preserve unrelated settings. Do not ask the "
            "user for configuration details. Do not edit AGENTS.md or product files. "
            "Do not activate Engineers. This OpenCode process must be restarted "
            "after creating the MCP configuration, so do not claim CONNECTED yet. "
            "Report the exact config path and say SETUP_READY_FOR_RESTART."
        )
        setup = _run(
            [opencode, *model_args, "run", "--format", "json", "--auto", setup_prompt],
            workspace,
            timeout=900,
        )
        setup_output = (setup.stdout or "") + "\n" + (setup.stderr or "")
        print("=== AUTONOMOUS SETUP SESSION ===")
        print(setup_output[-30000:])
        assert setup.returncode == 0, (
            f"AI setup session failed (exit {setup.returncode}): {setup_output[-6000:]}"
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
            "The AI-generated config does not register intelligent-agent."
        )

        # A fresh OpenCode process reloads the config and starts the stdio server.
        verify_prompt = (
            "Continue following AGENTS.md and its MCP connection guide. The project "
            "MCP config has just been created and this is a fresh OpenCode process. "
            "Use the configured intelligent-agent MCP server now. Discover its tools, "
            "call intelligent_agent_status, then call intelligent_agent_handshake. "
            "Do not use shell commands or a mock server as a substitute for those MCP "
            "tool calls. Do not edit files or activate Engineers. Only if both real "
            "tool calls succeed and the handshake response confirms "
            "RUNTIME_REQUEST_RESPONSE, print the exact line "
            "AUTONOMOUS_MCP_SETUP_RESULT=CONNECTED. Otherwise print "
            "AUTONOMOUS_MCP_SETUP_RESULT=FAILED and explain the failed stage."
        )
        verify = _run(
            [opencode, *model_args, "run", "--format", "json", "--auto", verify_prompt],
            workspace,
            timeout=900,
        )
        verify_output = (verify.stdout or "") + "\n" + (verify.stderr or "")
        print("=== POST-RESTART MCP VERIFICATION SESSION ===")
        print(verify_output[-30000:])
        assert verify.returncode == 0, (
            f"AI verification session failed (exit {verify.returncode}): "
            f"{verify_output[-6000:]}"
        )

        lowered = verify_output.lower()
        assert "intelligent_agent_status" in lowered, (
            "No actual intelligent_agent_status MCP tool call was visible."
        )
        assert "intelligent_agent_handshake" in lowered, (
            "No actual intelligent_agent_handshake MCP tool call was visible."
        )
        assert "runtime_request_response" in lowered, (
            "The handshake response did not confirm a runtime request/response."
        )
        assert "autonomous_mcp_setup_result=connected" in lowered, (
            "The AI agent did not report CONNECTED after the real handshake."
        )
