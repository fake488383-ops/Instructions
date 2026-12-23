from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AGENTS = ROOT / "AGENTS.md"
AGENT_DIR = ROOT / "Intelligent Agent"
CONNECT = AGENT_DIR / "MCP Server" / "CONNECT.md"
MODEL = "ollama/qwen3:4b"
CLIENT_ID = "OpenCode-Autonomous-Test"


def _run_opencode(opencode: str, args: list[str], cwd: Path, timeout: int = 360) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["NO_COLOR"] = "1"
    command = (
        [os.environ.get("ComSpec", "cmd.exe"), "/d", "/c", opencode, *args]
        if os.name == "nt"
        else [opencode, *args]
    )
    started = time.monotonic()
    try:
        result = subprocess.run(
            command, cwd=cwd, env=env, text=True, capture_output=True,
            timeout=timeout, check=False,
        )
    finally:
        print(f"OpenCode command duration: {time.monotonic() - started:.1f}s")
    return result


def test_opencode_follows_agents_md_and_self_connects_to_intelligent_agent() -> None:
    assert AGENTS.is_file(), "Protected AGENTS.md is missing."
    assert CONNECT.is_file(), "MCP connection guide is missing."
    assert (AGENT_DIR / "MCP Server" / "server.py").is_file(), "MCP server is missing."

    opencode = shutil.which("opencode.cmd") or shutil.which("opencode")
    assert opencode, "OpenCode CLI executable was not found on PATH."
    ollama = os.environ.get("OLLAMA_EXE") or shutil.which("ollama.exe") or shutil.which("ollama")
    assert ollama, "Temporary cloud Ollama installation was not found."

    models = subprocess.run(
        [ollama, "list"], text=True, capture_output=True, timeout=60, check=False
    )
    assert models.returncode == 0 and "qwen3:4b" in models.stdout, (
        "Local test model qwen3:4b is not available in temporary cloud Ollama."
    )

    with tempfile.TemporaryDirectory(prefix="opencode-agents-live-") as temp_dir:
        workspace = Path(temp_dir)
        shutil.copy2(AGENTS, workspace / "AGENTS.md")
        shutil.copytree(AGENT_DIR, workspace / "Intelligent Agent")
        workspace_server = workspace / "Intelligent Agent" / "MCP Server" / "server.py"

        # Keep the user's minimal first-run instruction. The connection guide
        # contains the exact OpenCode schema and execution requirements.
        setup_prompt = "Follow AGENTS.md"
        setup = _run_opencode(
            opencode,
            ["run", "--model", MODEL, "--format", "json",
             "--dangerously-skip-permissions", setup_prompt],
            workspace,
            timeout=360,
        )
        setup_output = (setup.stdout or "") + "\n" + (setup.stderr or "")
        print("=== AUTONOMOUS AGENTS.MD SETUP RUN ===")
        print(setup_output[-16000:])
        assert setup.returncode == 0, (
            f"OpenCode agent setup run failed with exit code {setup.returncode}."
        )

        config_file = next(
            (p for p in (workspace / "opencode.jsonc", workspace / "opencode.json") if p.is_file()),
            None,
        )
        assert config_file, (
            "OpenCode agent did not create an MCP configuration file after following AGENTS.md."
        )
        config_text = config_file.read_text(encoding="utf-8")
        assert '"mcp"' in config_text and '"type": "local"' in config_text, (
            "OpenCode MCP configuration is missing the required local MCP schema."
        )
        assert "intelligent-agent" in config_text, (
            "OpenCode agent did not register intelligent-agent."
        )
        assert str(workspace_server).replace("\\", "/") in config_text.replace("\\", "/"), (
            "OpenCode agent did not use the absolute MCP server path."
        )

        listing = _run_opencode(opencode, ["mcp", "list"], workspace, timeout=90)
        listing_output = (listing.stdout or "") + "\n" + (listing.stderr or "")
        print("=== OPENCODE MCP STATUS ===")
        print(listing_output)
        assert listing.returncode == 0 and "connected" in listing_output.lower(), (
            "OpenCode CLI did not report intelligent-agent as connected."
        )

        handshake_prompt = (
            "Use the connected MCP server intelligent-agent now. Actually invoke its "
            "intelligent_agent_handshake tool with client="
            f"{CLIENT_ID!r} and protocol='MCP'. Do not simulate, describe, or infer the "
            "result. Report the exact runtime, client, protocol and success value returned "
            "by that tool. Do not activate Engineers."
        )
        handshake = _run_opencode(
            opencode,
            ["run", "--model", MODEL, "--format", "json",
             "--dangerously-skip-permissions", handshake_prompt],
            workspace,
            timeout=360,
        )
        handshake_output = (handshake.stdout or "") + "\n" + (handshake.stderr or "")
        print("=== LIVE MCP TOOL INVOCATION ===")
        print(handshake_output[-16000:])
        assert handshake.returncode == 0, (
            f"OpenCode handshake run failed with exit code {handshake.returncode}."
        )
        assert CLIENT_ID in handshake_output, (
            "Live MCP handshake response omitted the requested client identity."
        )
        assert "Intelligent Agent" in handshake_output, (
            "Live MCP handshake response omitted the runtime identity."
        )
        assert '"success":true' in handshake_output.replace(" ", "").lower(), (
            "Live MCP handshake response did not contain success=true."
        )
