"""Evidence-driven bootstrap and MCP recovery preflight for Intelligent Brain.

This module never pretends that a config file is a live MCP connection. The MCP
client owns stdio process startup/handshake; this controller diagnoses local
configuration and validates tool exposure reported by the connected client.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REQUIRED_MCP_TOOLS = (
    "start_task",
    "record_runtime_check",
    "claim_task_file",
    "release_task_file",
    "record_host_operation",
    "get_workflow_status",
)

CONFIG_CANDIDATES = (
    Path("opencode.json"),
    Path(".opencode/opencode.json"),
    Path("mcp.json"),
    Path(".vscode/mcp.json"),
    Path(".kilocode/mcp.json"),
    Path(".opencode/mcp.json"),
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _read_json(path: Path) -> tuple[dict[str, Any] | None, str | None]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return None, f"{type(exc).__name__}: {exc}"
    return (value, None) if isinstance(value, dict) else (None, "Config root must be a JSON object.")


def discover_configurations(project_root: str | Path, home: str | Path | None = None) -> list[Path]:
    root = Path(project_root).expanduser().resolve()
    candidates = [root / item for item in CONFIG_CANDIDATES]
    user_home = Path(home).expanduser() if home is not None else Path.home()
    candidates.extend((user_home / ".config/opencode/opencode.json",
                       user_home / ".opencode/opencode.json"))
    seen: set[str] = set()
    found: list[Path] = []
    for path in candidates:
        key = os.path.normcase(str(path))
        if key not in seen and path.is_file():
            seen.add(key)
            found.append(path.resolve())
    return found


def _server_entries(payload: dict[str, Any]) -> dict[str, Any]:
    for key in ("mcpServers", "mcp", "servers"):
        value = payload.get(key)
        if isinstance(value, dict):
            return value
    return {}


def _resolve_command(command: str, config_dir: Path) -> str | None:
    candidate = Path(command).expanduser()
    if candidate.is_absolute() and candidate.is_file():
        return str(candidate.resolve())
    if candidate.parent != Path("."):
        local = (config_dir / candidate).resolve()
        if local.is_file():
            return str(local)
    return shutil.which(command)


def _resolve_script(args: list[Any], config_dir: Path, project_root: Path) -> tuple[str | None, str | None]:
    for raw in args:
        if not isinstance(raw, str):
            continue
        expanded = Path(os.path.expandvars(raw)).expanduser()
        candidates = [expanded] if expanded.is_absolute() else [
            config_dir / expanded, project_root / expanded
        ]
        for candidate in candidates:
            if candidate.is_file():
                return str(candidate.resolve()), None
        # Recover a case-only filename mismatch without modifying user config.
        for candidate in candidates:
            parent = candidate.parent
            if parent.is_dir():
                try:
                    match = next((item for item in parent.iterdir()
                                  if item.name.casefold() == candidate.name.casefold()
                                  and item.is_file()), None)
                except OSError:
                    match = None
                if match:
                    return str(match.resolve()), "CASE_MISMATCH"
    return None, None


def inspect_mcp_configuration(project_root: str | Path, home: str | Path | None = None) -> dict[str, Any]:
    root = Path(project_root).expanduser().resolve()
    configs = discover_configurations(root, home)
    if not configs:
        return {
            "status": "CONFIGURATION_NOT_FOUND",
            "configurations": [],
            "findings": ["No supported OpenCode/VS Code/Kilo MCP configuration was found in the inspected locations."],
            "next_action": "Locate the active MCP client configuration or create one using the repository's MCP example after confirming the actual workspace path.",
        }

    inspected: list[dict[str, Any]] = []
    for config_path in configs:
        payload, error = _read_json(config_path)
        if error:
            inspected.append({"path": str(config_path), "status": "INVALID_JSON", "error": error})
            continue
        entries = _server_entries(payload or {})
        intelligent = [(name, value) for name, value in entries.items()
                       if isinstance(value, dict) and ("intelligent" in name.casefold()
                       or "intelligent" in str(value.get("args", "")).casefold())]
        if not intelligent:
            inspected.append({"path": str(config_path), "status": "NO_INTELLIGENT_AGENT_ENTRY",
                              "server_names": list(entries)})
            continue
        for name, entry in intelligent:
            command = entry.get("command")
            args = entry.get("args", [])
            # OpenCode local MCP entries commonly use a command array; the
            # repository example and other clients may use command + args.
            if isinstance(command, list) and command and all(isinstance(item, str) for item in command):
                args = command[1:] + (args if isinstance(args, list) else [])
                command = command[0]
            if not isinstance(command, str) or not command.strip() or not isinstance(args, list):
                inspected.append({"path": str(config_path), "server": name,
                                  "status": "INVALID_SERVER_ENTRY"})
                continue
            executable = _resolve_command(command, config_path.parent)
            script, case_note = _resolve_script(args, config_path.parent, root)
            enabled = entry.get("disabled") is not True
            issues: list[str] = []
            if not enabled:
                issues.append("MCP server entry is disabled.")
            if executable is None:
                issues.append(f"Configured command is not available: {command}")
            if script is None:
                issues.append("Configured server script path does not resolve to an existing file.")
            if case_note == "CASE_MISMATCH":
                issues.append("Configured script filename differs only by letter case; update the config to the exact on-disk filename.")
            inspected.append({
                "path": str(config_path), "server": name,
                "status": "LOCAL_CONFIG_VALID" if not issues else "LOCAL_CONFIG_REPAIR_REQUIRED",
                "enabled": enabled, "command": command, "resolved_executable": executable,
                "args": args, "resolved_server_script": script,
                "case_mismatch": case_note == "CASE_MISMATCH", "issues": issues,
            })

    valid = [item for item in inspected if item.get("status") == "LOCAL_CONFIG_VALID"]
    if valid:
        status = "CLIENT_HANDSHAKE_REQUIRED"
        next_action = ("Reload/restart the MCP client and verify a real handshake. "
                       "A valid local config is not proof of a live connection.")
    elif any(item.get("status") == "LOCAL_CONFIG_REPAIR_REQUIRED" for item in inspected):
        status = "LOCAL_CONFIG_REPAIR_REQUIRED"
        next_action = "Repair the exact reported config/path/command issue through the authorized host actor, then rerun this preflight."
    else:
        status = "CONFIGURATION_REPAIR_REQUIRED"
        next_action = "Select or create the active client MCP entry, then rerun this preflight."
    return {
        "status": status, "checked_at": _utc_now(),
        "configurations": inspected,
        "findings": [issue for item in inspected for issue in item.get("issues", [])],
        "next_action": next_action,
        "live_connection_verified": False,
    }


def verify_session_capabilities(available_tool_names: list[str] | tuple[str, ...] | None) -> dict[str, Any]:
    if available_tool_names is None:
        return {
            "status": "SESSION_CAPABILITY_EVIDENCE_MISSING",
            "live_connection_verified": False,
            "required_tools": list(REQUIRED_MCP_TOOLS),
            "available_tools": [],
            "missing_tools": list(REQUIRED_MCP_TOOLS),
            "next_action": "Ask the connected IDE client to report its exposed MCP tool names; do not infer connection from config presence.",
        }
    available = {str(name).strip() for name in available_tool_names if str(name).strip()}
    missing = [name for name in REQUIRED_MCP_TOOLS if name not in available]
    return {
        "status": "MCP_TOOLS_INCOMPLETE" if missing else "MCP_SESSION_CAPABILITIES_VERIFIED",
        "live_connection_verified": not missing,
        "required_tools": list(REQUIRED_MCP_TOOLS),
        "available_tools": sorted(available),
        "missing_tools": missing,
        "next_action": ("Repair/reload the MCP client exposure for the missing tools and verify again."
                        if missing else "Proceed with the Brain readiness dispatcher and record actual operation evidence."),
    }


def run_recovery_preflight(project_root: str | Path, state_path: str | Path | None = None,
                           home: str | Path | None = None) -> dict[str, Any]:
    """Inspect local MCP startup prerequisites and persist a resumable checkpoint."""
    result = inspect_mcp_configuration(project_root, home)
    result["controller"] = "Intelligent Brain Recovery Controller"
    result["recovery_owner"] = "Intelligent Brain"
    result["execution_actor"] = "Connected IDE AI Agent"
    result["gateway_role"] = "MCP Server remains passive"
    result["checkpointed_at"] = _utc_now()
    result["checkpoint"] = "LOCAL_PREFLIGHT_COMPLETE"
    if state_path is not None:
        target = Path(state_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary_name = tempfile.mkstemp(prefix="recovery-", suffix=".tmp", dir=str(target.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(result, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
            Path(temporary_name).replace(target)
        finally:
            Path(temporary_name).unlink(missing_ok=True)
        result["checkpoint_path"] = str(target)
    return result
