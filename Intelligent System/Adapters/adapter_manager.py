"""Agent-neutral adapter registry and runtime bootstrap.
The connected host agent identifies itself and reports capabilities. This module
creates a local, auditable adapter profile under Intelligent System/Adapters.
It never edits host configuration, grants permissions, or bypasses approvals.
"""
from __future__ import annotations
import json, re, sys
from datetime import datetime, timezone
from pathlib import Path

CORE_ROOT = Path(__file__).resolve().parent.parent / "Core"
if str(CORE_ROOT) not in sys.path:
    sys.path.insert(0, str(CORE_ROOT))
from storage_safety import atomic_write_json, file_lock

ROOT = Path(__file__).resolve().parent.parent
ADAPTER_ROOT = Path(__file__).resolve().parent
SCHEMA_VERSION = 1
CAPABILITIES = {"mcp_tools", "project_read", "project_write", "terminal", "subagents", "browser", "ui_automation", "native_build", "file_edit"}

def _slug(value: str) -> str:
    if ".." in value or "/" in value or chr(92) in value:
        raise ValueError("agent_id cannot contain path traversal or separators")
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug or len(slug) > 64:
        raise ValueError("agent_id must contain 1-64 valid characters")
    return slug

def register_agent(agent_id: str, display_name: str, capabilities: list[str], mcp_connected: bool,
                   evidence: list[str] | None = None,
                   capability_evidence: dict[str, str | list[str]] | None = None) -> dict:
    if not isinstance(agent_id, str) or not isinstance(display_name, str) or not display_name.strip():
        raise ValueError("agent_id and display_name are required")
    if not isinstance(capabilities, list) or not all(isinstance(x, str) for x in capabilities):
        raise ValueError("capabilities must be a list of strings")
    unknown = sorted(set(capabilities) - CAPABILITIES)
    if unknown: raise ValueError("Unsupported capability names: " + ", ".join(unknown))
    if not isinstance(mcp_connected, bool): raise ValueError("mcp_connected must be boolean")
    if evidence is not None and (not isinstance(evidence, list) or not all(isinstance(x, str) and x.strip() for x in evidence)):
        raise ValueError("evidence must be a list of non-empty strings")
    if capability_evidence is not None and not isinstance(capability_evidence, dict):
        raise ValueError("capability_evidence must be an object")
    capability_evidence = capability_evidence or {}
    if set(capability_evidence) - set(capabilities):
        raise ValueError("capability evidence can only be supplied for declared capabilities")
    normalized_capability_evidence = {}
    for capability, proof in capability_evidence.items():
        proofs = [proof] if isinstance(proof, str) else proof
        if not isinstance(proofs, list) or not proofs or not all(isinstance(item, str) and item.strip() for item in proofs):
            raise ValueError("each capability requires non-empty evidence strings")
        normalized_capability_evidence[capability] = [item.strip() for item in proofs]
    slug = _slug(agent_id)
    folder = ADAPTER_ROOT / slug
    folder.mkdir(parents=True, exist_ok=True)
    profile = {"schema_version": SCHEMA_VERSION, "agent_id": slug, "display_name": display_name.strip(),
        "adapter_type": "universal-mcp-host-profile", "capabilities": sorted(set(capabilities)),
        "mcp_connected": mcp_connected, "status": ("CONNECTED" if mcp_connected and bool(evidence) else
            ("CONNECTION_EVIDENCE_REQUIRED" if mcp_connected else "CONNECTION_NOT_VERIFIED")),
        "evidence": evidence or [], "capability_evidence": normalized_capability_evidence,
        "verified_capabilities": sorted(normalized_capability_evidence) if mcp_connected and bool(evidence) else [],
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "limitations": ["Host configuration and permission grants remain controlled by the user/host.",
            "Capabilities are host-reported and are not considered verified without evidence.",
            "This profile does not implement unsupported native subagent or UI automation APIs."]}
    target = folder / "adapter.json"
    with file_lock(folder / ".adapter.lock"):
        atomic_write_json(target, profile)
    return {"status": profile["status"], "adapter_path": str(target), "agent_id": slug,
        "capabilities": profile["capabilities"], "verified_capabilities": profile["verified_capabilities"],
        "mcp_connected": mcp_connected, "evidence_count": len(profile["evidence"])}

def get_agent(agent_id: str) -> dict:
    slug = _slug(agent_id)
    target = ADAPTER_ROOT / slug / "adapter.json"
    if not target.is_file(): return {"status": "NOT_REGISTERED", "agent_id": slug}
    with file_lock(target.parent / ".adapter.lock"):
        if not target.is_file(): return {"status": "NOT_REGISTERED", "agent_id": slug}
        return json.loads(target.read_text(encoding="utf-8"))

def list_agents() -> dict:
    ADAPTER_ROOT.mkdir(parents=True, exist_ok=True)
    agents = []
    for path in sorted(ADAPTER_ROOT.glob("*/adapter.json")):
        try:
            agents.append(get_agent(path.parent.name))
        except (OSError, json.JSONDecodeError, TimeoutError):
            agents.append({"status": "INVALID_PROFILE", "path": str(path)})
    return {"count": len(agents), "agents": agents}
