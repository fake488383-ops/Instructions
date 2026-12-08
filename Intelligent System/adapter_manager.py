"""Agent-neutral adapter registry and runtime bootstrap.

The connected host agent identifies itself and reports capabilities. This module
creates a local, auditable adapter profile under Intelligent System/Adapters.
It never edits host configuration, grants permissions, or bypasses approvals.
"""
from __future__ import annotations
import json, re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
ADAPTER_ROOT = ROOT / "Adapters"
SCHEMA_VERSION = 1
CAPABILITIES = {
    "mcp_tools", "project_read", "project_write", "terminal", "subagents",
    "browser", "ui_automation", "native_build", "file_edit",
}

def _slug(value: str) -> str:
    if ".." in value or "/" in value or "\\\\" in value:\n        raise ValueError("agent_id cannot contain path traversal or separators")\n    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug or len(slug) > 64:
        raise ValueError("agent_id must contain 1-64 valid characters")
    return slug

def register_agent(agent_id: str, display_name: str, capabilities: list[str],
                   mcp_connected: bool, evidence: list[str] | None = None) -> dict:
    """Create/update an adapter profile from host-reported, evidence-qualified facts."""
    if not isinstance(agent_id, str) or not isinstance(display_name, str) or not display_name.strip():
        raise ValueError("agent_id and display_name are required")
    if not isinstance(capabilities, list) or not all(isinstance(x, str) for x in capabilities):
        raise ValueError("capabilities must be a list of strings")
    unknown = sorted(set(capabilities) - CAPABILITIES)
    if unknown:
        raise ValueError("Unsupported capability names: " + ", ".join(unknown))
    if not isinstance(mcp_connected, bool):
        raise ValueError("mcp_connected must be boolean")
    if evidence is not None and (not isinstance(evidence, list) or not all(isinstance(x, str) for x in evidence)):
        raise ValueError("evidence must be a list of strings")
    slug = _slug(agent_id)
    folder = ADAPTER_ROOT / slug
    folder.mkdir(parents=True, exist_ok=True)
    profile = {
        "schema_version": SCHEMA_VERSION,
        "agent_id": slug,
        "display_name": display_name.strip(),
        "adapter_type": "universal-mcp-host-profile",
        "capabilities": sorted(set(capabilities)),
        "mcp_connected": mcp_connected,
        "status": "CONNECTED" if mcp_connected else "CONNECTION_NOT_VERIFIED",
        "evidence": evidence or [],
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "limitations": [
            "Host configuration and permission grants remain controlled by the user/host.",
            "Capabilities are host-reported and are not considered verified without evidence.",
            "This profile does not implement unsupported native subagent or UI automation APIs."
        ],
    }
    target = folder / "adapter.json"
    temp = target.with_suffix(".json.tmp")
    temp.write_text(json.dumps(profile, indent=2), encoding="utf-8")
    temp.replace(target)
    return {"status": profile["status"], "adapter_path": str(target),
            "agent_id": slug, "capabilities": profile["capabilities"],
            "mcp_connected": mcp_connected, "evidence_count": len(profile["evidence"])}

def get_agent(agent_id: str) -> dict:
    slug = _slug(agent_id)
    target = ADAPTER_ROOT / slug / "adapter.json"
    if not target.is_file():
        return {"status": "NOT_REGISTERED", "agent_id": slug}
    data = json.loads(target.read_text(encoding="utf-8"))
    return data

def list_agents() -> dict:
    ADAPTER_ROOT.mkdir(parents=True, exist_ok=True)
    agents = []
    for path in sorted(ADAPTER_ROOT.glob("*/adapter.json")):
        try:
            agents.append(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            agents.append({"status": "INVALID_PROFILE", "path": str(path)})
    return {"count": len(agents), "agents": agents}
