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
AGENTS = ROOT / "AGENTS.md"
CONNECT = ROOT / "Intelligent Agent" / "MCP Server" / "CONNECT.md"
MODEL = "ollama/qwen3:4b"
CLIENT_ID = "OpenCode-Autonomous-Test"


def _run_opencode(opencode: str, args: list[str], cwd: Path, timeout: int = 600) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["NO_COLOR"] = "1"
    if os.name == "nt":
        command = [os.environ.get("ComSpec", "cmd.exe"), "/d", "/c", opencode, *args]
    else:
        command = [opencode, *args]
    return subprocess.run(
        command,
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        timeout=timeout,
        check=False,
    )


def test_opencode_follows_agents_md_and_self_connects_to_intelligent_agent() -> None:
    assert AGENTS.is_file(), "Protected AGENTS.md is missing."
    assert CONNECT.is_file(), "MCP connection guide is missing."
    assert SERVER.is_file(), "Intelligent Agent MCP server is missing."

    opencode = shutil.which("opencode.cmd") or shutil.which("opencode")
    assert opencode, "OpenCode CLI executable was not found on PATH."
    ollama = os.environ.get("OLLAMA_EXE") or shutil.which("ollama.exe") or shutil.which("ollama")
    assert ollama, "Temporary cloud Ollama installation was not found."

    tags = subprocess.run(
        [ollama, "list"], text=True, capture_output=True, timeout=60, check=False
    )
    assert tags.returncode == 0 and "qwen3:4b" in tags.stdout, (
        "Local test model qwen3:4b is not available in temporary cloud Ollama."
    )

    with tempfile.TemporaryDirectory(prefix="opencode-agents-live-") as temp_dir:
        workspace = Path(temp_dir)
        shutil.copy2(AGENTS, workspace / "AGENTS.md")
        shutil.copytree(ROOT / "Intelligent Agent", workspace / "Intelligent Agent")

        # First real OpenCode model run: it must read the repository instructions
        # and create its own MCP registration in this isolated temporary workspace.
        setup_prompt = (
            "Follow AGENTS.md exactly. This is ONLY an MCP connection verification task. "
            "Read AGENTS.md first, then discover Intelligent Agent and read "
            "Intelligent Agent/MCP Server/CONNECT.md. Follow its required sequence. "
            "Inspect the current OpenCode configuration and official supported schema. "
            "Configure this OpenCode workspace to start the local MCP server at "
            "Intelligent Agent/MCP Server/server.py using the active Python executable "
            f"{sys.executable!r} and absolute server path {str(workspace / \"Intelligent Agent\" / \"MCP Server\" / \"server.py\")!r}. Use server name "
            "intelligent-agent, local stdio transport, workspace root as cwd, "
            "codemode false, and legacy protocol if needed. Preserve unrelated settings. "
            "Do not edit AGENTS.md or any Intelligent Agent source files. Do not activate "
            "Engineers. Then run OpenCode's own MCP status/list command and verify the "
            "server is connected. Do not claim success unless the CLI reports connected. "
            "This test workspace is disposable."
        )
        setup = _run_opencode(
            opencode,
            ["run", "--model", MODEL, "--format", "json", "--dangerously-skip-permissions", setup_prompt],
            workspace,
            timeout=900,
        )
        setup_output = (setup.stdout or "") + "\\n" + (setup.stderr or "")
        print("=== AUTONOMOUS AGENTS.MD SETUP RUN ===")
        print(setup_output[-16000:])
        assert setup.returncode == 0, (
            f"OpenCode agent setup run failed with exit code {setup.returncode}."
        )

        configs = [workspace / "opencode.jsonc", workspace / "opencode.json"]
        config_file = next((p for p in configs if p.is_file()), None)
        assert config_file, (
            "OpenCode agent did not create an MCP configuration file after following AGENTS.md."
        )
        config_text = config_file.read_text(encoding="utf-8")
        assert "intelligent-agent" in config_text, (
            "OpenCode agent did not register the intelligent-agent MCP server."
        )
        assert str(SERVER).replace("\\", "/") in config_text.replace("\\", "/"), (
            "OpenCode agent did not use the absolute MCP server path."
        )

        listing = _run_opencode(opencode, ["mcp", "list"], workspace, timeout=180)
        listing_output = (listing.stdout or "") + "\\n" + (listing.stderr or "")
        print("=== OPENCODE MCP STATUS ===")
        print(listing_output)
        assert listing.returncode == 0 and "connected" in listing_output.lower(), (
            "OpenCode CLI did not report intelligent-agent as connected."
        )

        # A fresh OpenCode process must discover and invoke the live MCP tool.
        handshake_prompt = (
            "Use the connected MCP server intelligent-agent now. Actually invoke its "
            "intelligent_agent_handshake tool with client="
            f"{CLIENT_ID!r} and protocol='MCP'. Do not simulate, describe, or infer the "
            "result. Report the exact runtime, client, protocol and success value returned "
            "by that tool. Do not activate Engineers."
        )
        handshake = _run_opencode(
            opencode,
            ["run", "--model", MODEL, "--format", "json", "--dangerously-skip-permissions", handshake_prompt],
            workspace,
            timeout=900,
        )
        handshake_output = (handshake.stdout or "") + "\\n" + (handshake.stderr or "")
        print("=== LIVE MCP TOOL INVOCATION ===")
        print(handshake_output[-16000:])
        assert handshake.returncode == 0, (
            f"OpenCode handshake run failed with exit code {handshake.returncode}."
        )
        assert CLIENT_ID in handshake_output, (
            "The live MCP handshake response did not include the requested client identity."
        )
        assert "Intelligent Agent" in handshake_output, (
            "The live MCP handshake response did not identify the Intelligent Agent runtime."
        )
        assert '"success":true' in handshake_output.replace(" ", "").lower(), (
            "The live MCP handshake response did not contain success=true."
        )
