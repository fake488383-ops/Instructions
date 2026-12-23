"""Central activation and assessment gate for the fixed 25-Engineer team.

This module prepares each Engineer's authoritative context. The connected AI
agent performs the actual reasoning and submits each independent assessment.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

AGENT_ROOT = Path(__file__).resolve().parents[1]
ENGINEER_ROOT = AGENT_ROOT / "Engineer Team"

ENGINEERS = (
    "Architecture", "UI-UX", "AI-ML", "Backend", "Blockchain",
    "Cross-Platform", "Database", "DevOps", "Digital Twin", "Frontend",
    "Geospatial", "Governance", "Knowledge", "Networking", "Observability",
    "Performance", "Privacy", "Quantum Computing", "Release", "Reliability",
    "Robotics", "Security", "Sustaining", "QA Automation", "QA Testing",
)
ENGINEER_FOLDER_NAMES = tuple(
    "Geospatial Systems Engineer" if domain == "Geospatial" else f"{domain} Engineer"
    for domain in ENGINEERS
)

class BrainActivationError(RuntimeError):
    """Raised when the complete canonical team cannot be activated."""

def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise BrainActivationError(f"Expected JSON object: {path}")
    return value

def activate_all() -> dict[str, Any]:
    """Load and activate all 25 Engineer contexts, or fail closed.

    Activation means loading each Engineer's identity, instructions, capabilities,
    configuration and permission boundaries into an activation record. It does not
    pretend to invoke 25 separate LLMs; the connected host AI performs reasoning.
    """
    folders = {p.name for p in ENGINEER_ROOT.iterdir() if p.is_dir()}
    expected = set(ENGINEER_FOLDER_NAMES)
    if folders != expected:
        missing, extra = sorted(expected - folders), sorted(folders - expected)
        raise BrainActivationError(f"Engineer roster mismatch; missing={missing}; extra={extra}")

    activated = []
    for domain, engineer_name in zip(ENGINEERS, ENGINEER_FOLDER_NAMES):
        folder = ENGINEER_ROOT / engineer_name
        instruction = folder / "Identity" / "Instruction.md"
        capabilities = folder / "Identity" / "Capabilities.json"
        config = folder / "Governance" / "Configuration.json"
        permissions = folder / "Governance" / "Permissions.json"
        for required in (instruction, capabilities, config, permissions):
            if not required.is_file():
                raise BrainActivationError(f"{domain} Engineer missing {required.relative_to(folder)}")
        cfg = _load_json(config)
        caps = _load_json(capabilities)
        policy = _load_json(permissions)
        if cfg.get("enabled") is not True:
            raise BrainActivationError(f"{domain} Engineer is disabled")
        if cfg.get("role") != engineer_name or caps.get("role") != engineer_name:
            raise BrainActivationError(f"{domain} Engineer identity mismatch")
        if not isinstance(policy.get("allow"), list) or not isinstance(policy.get("deny"), list):
            raise BrainActivationError(f"{domain} Engineer permission policy is invalid")
        activated.append({
            "engineer": engineer_name,
            "domain": domain,
            "activation": "ACTIVE",
            "instruction_path": str(instruction.relative_to(AGENT_ROOT)),
            "instruction": instruction.read_text(encoding="utf-8"),
            "capabilities": caps,
            "configuration": cfg,
            "permissions": policy,
            "assessment_status": "PENDING",
        })
    return {
        "brain": "Intelligent Brain",
        "status": "ACTIVE" if len(activated) == 25 else "FAILED",
        "required_engineers": 25,
        "activated_engineers": len(activated),
        "assessment_gate": "25/25_REQUIRED",
        "implementation_allowed": False,
        "engineers": activated,
    }

def validate_assessment_gate(assessments: list[dict[str, Any]]) -> dict[str, Any]:
    """Permit implementation only after 25 distinct, complete assessments."""
    submitted = {}
    for item in assessments:
        if not isinstance(item, dict):
            continue
        name = item.get("engineer")
        if name in set(ENGINEER_FOLDER_NAMES):
            submitted[name] = item
    missing = [name for name in ENGINEER_FOLDER_NAMES if name not in submitted]
    complete = all(
        all(isinstance(item.get(field), str) and item[field].strip()
            for field in ("findings", "risks", "requirements", "recommendations"))
        for item in submitted.values()
    ) and not missing
    return {
        "status": "READY_TO_START" if complete else "WAITING_FOR_25_OF_25",
        "received": len(submitted),
        "required": 25,
        "missing": missing,
        "implementation_allowed": complete,
    }
