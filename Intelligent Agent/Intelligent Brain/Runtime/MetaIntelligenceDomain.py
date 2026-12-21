"""Meta-Intelligence Domain hierarchy and controlled self-expansion.

The root domain is initialized without pre-creating child domains. Child domains
are created only after an explicit user authorization reference. Capabilities
remain managed by the existing evidence-gated capability lifecycle.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

BRAIN_ROOT = Path(__file__).resolve().parent.parent
DOMAIN_ROOT = BRAIN_ROOT / "Meta-Intelligence Domain"
RUNTIME_ROOT = BRAIN_ROOT / "runtime" / "meta_intelligence"
DOMAIN_REGISTRY = RUNTIME_ROOT / "domain_registry.json"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _read(path: Path, fallback: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return fallback


def _write(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


class MetaIntelligenceDomain:
    """Root intelligence domain; supports user-authorized future domain growth."""

    def __init__(self, domain_root: str | Path | None = None,
                 registry_path: str | Path | None = None) -> None:
        self.domain_root = Path(domain_root).expanduser().resolve() if domain_root else DOMAIN_ROOT
        self.registry_path = Path(registry_path).expanduser().resolve() if registry_path else (
            RUNTIME_ROOT / "domain_registry.json"
        )

    def status(self) -> dict[str, Any]:
        registry = _read(self.registry_path, None)
        if not isinstance(registry, dict) or not isinstance(registry.get("domains"), list):
            registry = {
                "schema_version": 1,
                "root_domain": "Meta-Intelligence Domain",
                "domains": [],
                "updated_at": _now(),
            }
        return {
            "architecture": "Meta-Intelligence Domain",
            "status": "ACTIVE" if self.domain_root.is_dir() else "DOMAIN_FILES_MISSING",
            "root_domain": str(self.domain_root),
            "child_domains_created": len(registry["domains"]),
            "child_domains": registry["domains"],
            "initial_child_domains": "NONE_BY_USER_DIRECTION",
            "domain_creation_policy": "CREATE_ONLY_AFTER_EXPLICIT_USER_INSTRUCTION",
            "capability_lifecycle": "DISCOVER -> PROPOSE -> AUTHORIZED_IMPLEMENTATION -> TEST -> INDEPENDENT_QA -> BRAIN_AUDIT -> ACTIVATE",
            "self_evolution_policy": "Discover gaps autonomously; do not create child-domain folders until explicitly instructed by the user.",
        }

    def propose_child_domain(self, name: str, purpose: str,
                             evidence: list[str]) -> dict[str, Any]:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("A child-domain name is required.")
        if not isinstance(purpose, str) or not purpose.strip():
            raise ValueError("A child-domain purpose is required.")
        if not isinstance(evidence, list) or not evidence or not all(
            isinstance(item, str) and item.strip() for item in evidence
        ):
            raise ValueError("Evidence for the proposed domain is required.")
        proposal = {
            "proposal_id": "DOM-" + uuid4().hex[:12].upper(),
            "name": name.strip(),
            "purpose": purpose.strip(),
            "evidence": [item.strip() for item in evidence],
            "state": "PROPOSED_REQUIRES_USER_INSTRUCTION",
            "created_at": _now(),
        }
        proposals_path = self.registry_path.with_name("domain_proposals.json")
        proposals = _read(proposals_path, [])
        if not isinstance(proposals, list):
            proposals = []
        proposals.append(proposal)
        _write(proposals_path, proposals)
        return {"status": proposal["state"], "proposal": proposal}

    def create_child_domain(self, name: str, purpose: str,
                            authorization_reference: str,
                            *, explicit_user_authorization: bool = False) -> dict[str, Any]:
        if explicit_user_authorization is not True or not (
            isinstance(authorization_reference, str) and authorization_reference.strip()
        ):
            raise PermissionError("Creating a child domain requires an explicit user instruction and its reference.")
        if not isinstance(name, str) or not name.strip() or not isinstance(purpose, str) or not purpose.strip():
            raise ValueError("A valid domain name and purpose are required.")
        slug = re.sub(r"[^a-z0-9]+", "-", name.casefold()).strip("-")
        if not slug:
            raise ValueError("Domain name must produce a safe folder name.")
        clean_name = name.strip()
        if "/" in clean_name or chr(92) in clean_name or clean_name in {".", ".."}:
            raise ValueError("Child-domain name must be a single safe folder name.")
        target = (self.domain_root / clean_name).resolve()
        if not target.is_relative_to(self.domain_root) or target.parent != self.domain_root:
            raise ValueError("Child-domain path escapes the immediate root-domain level.")
        if target.exists():
            raise FileExistsError(f"Child domain already exists: {target.name}")
        target.mkdir(parents=True)
        manifest = {
            "schema_version": 1,
            "domain_id": slug,
            "name": name.strip(),
            "purpose": purpose.strip(),
            "parent_domain": "Meta-Intelligence Domain",
            "authorization_reference": authorization_reference.strip(),
            "created_at": _now(),
            "capabilities": [],
            "child_domains": [],
        }
        _write(target / "Domain.json", manifest)
        (target / "README.md").write_text(
            "# " + name.strip() + "\n\n"
            "Implement this domain only through the authorized IDE agent and evidence-gated workflow.\n",
            encoding="utf-8",
        )
        registry = _read(self.registry_path, {
            "schema_version": 1, "root_domain": "Meta-Intelligence Domain", "domains": []
        })
        if not isinstance(registry, dict) or not isinstance(registry.get("domains"), list):
            raise ValueError("Domain registry is invalid; refusing to overwrite it.")
        registry["domains"].append(manifest)
        registry["updated_at"] = _now()
        _write(self.registry_path, registry)
        return {"status": "DOMAIN_CREATED", "domain": manifest, "path": str(target)}
