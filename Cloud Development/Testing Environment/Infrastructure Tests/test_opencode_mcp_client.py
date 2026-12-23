from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import quote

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
    """Verify OpenCode's own MCP setup command registers and starts the server."""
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

        # Let OpenCode create its own project configuration. This exercises
        # the supported CLI setup path instead of testing a hand-written file.
        add = _run_opencode(
            opencode,
            [
                "mcp",
                "add",
                "intelligent-agent",
                "--",
                str(Path(os.sys.executable).resolve()),
                str(workspace_server),
            ],
            workspace,
            timeout=120,
        )
        add_output = (add.stdout or "") + "\\n" + (add.stderr or "")
        print("=== OPENCODE MCP ADD ===")
        print(add_output[-12000:])
        assert add.returncode == 0, (
            f"OpenCode MCP registration command failed: {add_output[-4000:]}"
        )

        config_candidates = [
            workspace / "opencode.json",
            workspace / "opencode.jsonc",
        ]
        config_file = next((p for p in config_candidates if p.is_file()), None)
        assert config_file is not None, (
            "OpenCode mcp add did not create a project configuration file."
        )
        config_text = config_file.read_text(encoding="utf-8")
        print("=== OPENCODE GENERATED PROJECT CONFIG ===")
        print(config_text)
        assert "intelligent-agent" in config_text.lower(), (
            "OpenCode-generated config does not contain intelligent-agent."
        )

        debug_config = _run_opencode(
            opencode, ["debug", "config"], workspace, timeout=120
        )
        debug_output = (debug_config.stdout or "") + "\\n" + (debug_config.stderr or "")
        print("=== OPENCODE RESOLVED CONFIG SOURCES ===")
        print(debug_output[-12000:])
        assert debug_config.returncode == 0, (
            f"OpenCode could not inspect resolved config: {debug_output[-4000:]}"
        )
        assert "intelligent-agent" in debug_output.lower(), (
            "OpenCode did not load the project MCP config source."
        )

        # OpenCode 2.6.x has a cold-location race: mcp list can read an
        # empty MCP registry before the location's config plugins register it.
        # Prime the exact project location through the documented API, then
        # poll until the local stdio server has completed its connection.
        location = quote(str(workspace), safe="")
        api_path = f"/api/mcp?location[directory]={location}"
        warm = _run_opencode(
            opencode, ["api", "get", api_path], workspace, timeout=120
        )
        warm_output = (warm.stdout or "") + "\\n" + (warm.stderr or "")
        print("=== OPENCODE MCP LOCATION INITIALIZATION ===")
        print(warm_output[-12000:])
        assert warm.returncode == 0, (
            f"OpenCode could not initialize the project MCP location: {warm_output[-4000:]}"
        )

        listing = None
        output = ""
        for attempt in range(12):
            listing = _run_opencode(
                opencode, ["mcp", "list"], workspace, timeout=120
            )
            output = (listing.stdout or "") + "\\n" + (listing.stderr or "")
            print(f"OpenCode MCP list attempt {attempt + 1}: {output.strip()}")
            if "intelligent-agent" in output.lower() and "connected" in output.lower():
                break
            time.sleep(1)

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

        catalog = _run_opencode(
            opencode, ["api", "get", api_path], workspace, timeout=120
        )
        catalog_output = (catalog.stdout or "") + "\\n" + (catalog.stderr or "")
        print("=== OPENCODE MCP REGISTRY AFTER CONNECTION ===")
        print(catalog_output[-12000:])
        assert catalog.returncode == 0, (
            f"OpenCode MCP registry query failed: {catalog_output[-4000:]}"
        )
        registry = json.loads(catalog.stdout)
        server_entry = next(
            (
                item for item in registry.get("data", [])
                if item.get("name") == "intelligent-agent"
            ),
            None,
        )
        assert server_entry is not None, (
            "OpenCode MCP registry does not contain intelligent-agent after connection."
        )
        assert server_entry.get("status", {}).get("status") == "connected", (
            f"OpenCode MCP registry reports an unexpected status: {server_entry.get('status')}"
        )

        # Release OpenCode and its stdio child before the temporary workspace is removed.
        stopped = _run_opencode(
            opencode, ["service", "stop"], workspace, timeout=30
        )
        stop_output = (stopped.stdout or "") + "\\n" + (stopped.stderr or "")
        print("=== OPENCODE SERVICE CLEANUP ===")
        print(stop_output[-4000:])
        assert stopped.returncode == 0, (
            f"OpenCode service did not stop cleanly: {stop_output[-2000:]}"
        )
