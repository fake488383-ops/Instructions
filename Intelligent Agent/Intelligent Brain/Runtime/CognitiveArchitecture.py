"""Meta-Intelligence Domain Architecture for the Intelligent Brain.

This module provides one unified capability model. Built-in cognitive capabilities
are always part of the architecture; new capabilities move through a proposal,
implementation, independent verification and activation lifecycle. This module
never executes generated code or silently modifies its own source.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

BRAIN_ROOT = Path(__file__).resolve().parent.parent
COGNITIVE_ROOT = BRAIN_ROOT / "runtime" / "cognitive"
REGISTRY_PATH = COGNITIVE_ROOT / "capability_registry.json"
PROPOSALS_PATH = COGNITIVE_ROOT / "capability_proposals.json"

ARCHITECTURE_NAME = "Meta-Intelligence Domain"

CORE_CAPABILITIES = (
    {"id": "autonomous_reasoning", "name": "Autonomous Reasoning", "purpose": "Analyze context, evidence and alternatives independently."},
    {"id": "decision_making", "name": "Decision Making", "purpose": "Select and justify the best permitted action from available evidence."},
    {"id": "planning", "name": "Planning", "purpose": "Create, sequence and adapt action plans against goals and constraints."},
    {"id": "self_monitoring", "name": "Self-Monitoring", "purpose": "Monitor Brain operations, state, evidence and outcomes."},
    {"id": "self_diagnosis", "name": "Self-Diagnosis", "purpose": "Identify root causes in Brain and framework operations."},
    {"id": "self_repair", "name": "Self-Repair", "purpose": "Coordinate safe, reversible repairs and verify their results."},
    {"id": "self_learning", "name": "Self-Learning", "purpose": "Learn from evidence-verified outcomes and revalidate lessons before reuse."},
    {"id": "self_evolution", "name": "Self-Evolution", "purpose": "Discover, propose, develop and integrate verified improvements and new capabilities."},
    {"id": "self_optimization", "name": "Self-Optimization", "purpose": "Measure outcomes and improve strategies without bypassing governance."},
    {"id": "adaptive_intelligence", "name": "Adaptive Intelligence", "purpose": "Change strategy when context or fresh evidence changes."},
    {"id": "capability_discovery", "name": "Capability Discovery", "purpose": "Identify missing capabilities and evaluate whether they are needed."},
    {"id": "capability_development", "name": "Capability Development", "purpose": "Manage the proposal-to-verified-integration lifecycle for new capabilities."},
)

PROTECTED_TERMS = (
    "agents.md", "permission", "security boundary", "governance boundary",
    "mcp authority", "system authority", "credential", "secret",
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _read_json(path: Path, fallback: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return fallback


def _atomic_write(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def _valid_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


class CognitiveArchitecture:
    """Meta-Intelligence capability registry with controlled capability lifecycle."""

    def __init__(self, root: str | Path | None = None) -> None:
        self.root = Path(root).expanduser().resolve() if root else COGNITIVE_ROOT
        self.registry_path = self.root / "capability_registry.json"
        self.proposals_path = self.root / "capability_proposals.json"

    def status(self) -> dict[str, Any]:
        registry = _read_json(self.registry_path, None)
        if not isinstance(registry, dict) or not isinstance(registry.get("capabilities"), list):
            registry = {
                "schema_version": 1,
                "architecture": ARCHITECTURE_NAME,
                "capabilities": [dict(item, state="ACTIVE", source="CORE") for item in CORE_CAPABILITIES],
                "updated_at": _utc_now(),
            }
        return {
            "architecture": ARCHITECTURE_NAME,
            "status": "ACTIVE",
            "core_capabilities": [dict(item) for item in CORE_CAPABILITIES],
            "registered_capabilities": registry["capabilities"],
            "capability_count": len(registry["capabilities"]),
            "new_capability_policy": "PROPOSE -> IMPLEMENT VIA AUTHORIZED IDE AGENT -> FOCUSED TESTS -> REGRESSION -> INDEPENDENT QA -> BRAIN AUDIT -> ACTIVATE",
            "self_modification": "No silent source changes; protected governance, permissions, security and AGENTS.md remain immutable.",
        }

    def propose_capability(
        self, capability_id: str, name: str, purpose: str,
        evidence: list[str], approach: str, test_plan: list[str],
        rollback_plan: str,
    ) -> dict[str, Any]:
        if not isinstance(capability_id, str) or not re.fullmatch(r"[a-z][a-z0-9_]{2,63}", capability_id):
            raise ValueError("capability_id must be lowercase snake_case.")
        if not all(_valid_text(value) for value in (name, purpose, approach, rollback_plan)):
            raise ValueError("Name, purpose, approach and rollback plan are required.")
        if not isinstance(evidence, list) or not evidence or not all(_valid_text(item) for item in evidence):
            raise ValueError("Evidence explaining the capability gap is required.")
        if not isinstance(test_plan, list) or not test_plan or not all(_valid_text(item) for item in test_plan):
            raise ValueError("A focused and regression test plan is required.")
        protected_text = " ".join((capability_id, name, purpose)).casefold()
        if any(term in protected_text for term in PROTECTED_TERMS):
            raise PermissionError("Protected governance, security, permissions, credentials and AGENTS.md cannot be evolved.")
        proposals = _read_json(self.proposals_path, [])
        if not isinstance(proposals, list):
            proposals = []
        if any(item.get("capability_id") == capability_id and item.get("state") != "REJECTED" for item in proposals if isinstance(item, dict)):
            raise ValueError("A proposal for this capability already exists.")
        proposal = {
            "proposal_id": "CAP-" + uuid4().hex[:12].upper(),
            "capability_id": capability_id, "name": name.strip(),
            "purpose": purpose.strip(), "gap_evidence": [item.strip() for item in evidence],
            "implementation_approach": approach.strip(), "test_plan": [item.strip() for item in test_plan],
            "rollback_plan": rollback_plan.strip(), "state": "PROPOSED",
            "created_at": _utc_now(),
        }
        proposals.append(proposal)
        _atomic_write(self.proposals_path, proposals)
        return {"status": "PROPOSED", "proposal": proposal,
                "next_owner": "Intelligent Brain coordinates; connected IDE AI Agent performs authorized implementation."}

    def activate_capability(
        self, proposal_id: str, implementation_ref: str,
        focused_tests: dict[str, Any], regression_tests: dict[str, Any],
        independent_qa: dict[str, Any], brain_audit: dict[str, Any],
        rollback_ref: str,
    ) -> dict[str, Any]:
        if not all(_valid_text(value) for value in (proposal_id, implementation_ref, rollback_ref)):
            raise ValueError("Proposal, implementation and rollback references are required.")
        proposals = _read_json(self.proposals_path, [])
        if not isinstance(proposals, list):
            raise ValueError("Capability proposal store is invalid.")
        proposal = next((item for item in proposals if isinstance(item, dict) and item.get("proposal_id") == proposal_id), None)
        if proposal is None:
            raise KeyError("Unknown capability proposal.")
        if proposal.get("state") != "PROPOSED":
            raise ValueError("Only a PROPOSED capability can be activated.")
        gates = {"focused_tests": focused_tests, "regression_tests": regression_tests,
                 "independent_qa": independent_qa, "brain_audit": brain_audit}
        for gate, result in gates.items():
            if not isinstance(result, dict) or result.get("status") != "PASS" or not _valid_text(result.get("evidence")):
                raise PermissionError(f"{gate} requires evidence-backed PASS before capability activation.")
        registry = _read_json(self.registry_path, None)
        if not isinstance(registry, dict) or not isinstance(registry.get("capabilities"), list):
            registry = {"schema_version": 1, "architecture": ARCHITECTURE_NAME,
                        "capabilities": [dict(item, state="ACTIVE", source="CORE") for item in CORE_CAPABILITIES]}
        if any(item.get("id") == proposal["capability_id"] for item in registry["capabilities"] if isinstance(item, dict)):
            raise ValueError("Capability is already registered.")
        active = {"id": proposal["capability_id"], "name": proposal["name"],
                  "purpose": proposal["purpose"], "state": "ACTIVE", "source": "VERIFIED_EXTENSION",
                  "implementation_ref": implementation_ref, "rollback_ref": rollback_ref,
                  "verification": {name: value for name, value in gates.items()},
                  "activated_at": _utc_now()}
        registry["capabilities"].append(active)
        registry["updated_at"] = _utc_now()
        proposal["state"] = "ACTIVE"
        proposal["activation"] = active
        _atomic_write(self.registry_path, registry)
        _atomic_write(self.proposals_path, proposals)
        return {"status": "ACTIVATED", "capability": active}


# Backward-compatible public name: existing Brain integrations keep working.
MetaIntelligenceCapabilityArchitecture = CognitiveArchitecture
