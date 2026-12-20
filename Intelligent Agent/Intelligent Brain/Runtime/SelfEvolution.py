"""Guarded self-evolution decision engine for Intelligent Brain."""
from __future__ import annotations
from pathlib import PurePosixPath
from typing import Any

PROTECTED_PATHS = {"AGENTS.md"}
PROTECTED_PREFIXES = (
    ".git/",
    "Intelligent Agent/Intelligent Brain/Governance/",
    "Intelligent Agent/Intelligent Brain/Identity/",
    "Intelligent Agent/MCP Server/",
    "Intelligent Agent/Configuration/",
)
REQUIRED_PROPOSAL_FIELDS = ("problem", "root_cause_evidence", "proposed_change",
                            "affected_files", "verification_plan", "rollback_plan")


def analyze_signal(signal: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(signal, dict):
        raise TypeError("Evolution signal must be an object.")
    source, observation = str(signal.get("source", "")).strip(), str(signal.get("observation", "")).strip()
    evidence = signal.get("evidence")
    if not source or not observation or not isinstance(evidence, list) or not evidence:
        raise ValueError("Signal requires source, observation and non-empty evidence.")
    return {"status": "FINDING_RECORDED", "source": source, "observation": observation,
            "evidence": [str(x) for x in evidence if str(x).strip()],
            "verified": signal.get("verified") is True,
            "learning_eligible": signal.get("verified") is True}


def create_evolution_proposal(finding: dict[str, Any], proposal: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(finding, dict) or finding.get("status") != "FINDING_RECORDED":
        raise ValueError("A recorded finding is required.")
    if not isinstance(proposal, dict):
        raise TypeError("Proposal must be an object.")
    missing = [key for key in REQUIRED_PROPOSAL_FIELDS if not proposal.get(key)]
    if missing:
        raise ValueError("Proposal is incomplete: " + ", ".join(missing))
    files = proposal["affected_files"]
    if not isinstance(files, list) or not files:
        raise ValueError("affected_files must be a non-empty list.")
    blocked = []
    for raw in files:
        parsed = PurePosixPath(str(raw).replace("\\", "/"))
        path = str(parsed)
        if (parsed.is_absolute() or ".." in parsed.parts
                or path in PROTECTED_PATHS
                or any(part.casefold() == "agents.md" for part in parsed.parts)
                or path.startswith(PROTECTED_PREFIXES)):
            blocked.append(path)
    if blocked:
        return {"status": "REJECTED_PROTECTED_SCOPE", "blocked_files": blocked,
                "reason": "Self-evolution cannot modify protected instructions, identity, governance, MCP or system configuration."}
    return {"status": "PROPOSAL_READY_FOR_GATED_EXECUTION", "finding": finding, "proposal": proposal,
            "execution_owner": "Connected IDE AI Agent through authorized MCP capabilities",
            "decision_owner": "Intelligent Brain",
            "qa_owners": ["QA Automation Engineer", "QA Testing Engineer"],
            "automatic_execution_allowed": True,
            "conditions": [
                "Change must remain inside declared affected_files and approved workspace.",
                "Capture before/after evidence and preserve a rollback reference.",
                "Run declared tests and relevant regression suite.",
                "Require independent QA evidence before promotion.",
                "Stop for a genuine external or authorization blocker.",
            ]}


def evaluate_promotion(proposal_result: dict[str, Any], evidence: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(proposal_result, dict) or proposal_result.get("status") != "PROPOSAL_READY_FOR_GATED_EXECUTION":
        return {"status": "NOT_ELIGIBLE", "reason": "No valid gated proposal exists."}
    if not isinstance(evidence, dict):
        raise TypeError("Promotion evidence must be an object.")
    required = ("change_scope_verified", "tests", "qa_automation", "qa_testing",
                "rollback_reference", "before_after_evidence")
    missing = [key for key in required if not evidence.get(key)]
    if missing:
        return {"status": "PROMOTION_BLOCKED", "missing_evidence": missing}
    if evidence.get("change_scope_verified") is not True:
        return {"status": "PROMOTION_BLOCKED", "reason": "Changed files exceed or differ from approved scope."}
    for key in ("tests", "qa_automation", "qa_testing"):
        item = evidence.get(key)
        if not isinstance(item, dict) or str(item.get("status", "")).upper() != "PASS" or not item.get("evidence"):
            return {"status": "PROMOTION_BLOCKED", "reason": key + " requires PASS with inspectable evidence."}
    return {"status": "PROMOTION_APPROVED", "learning_eligible": True,
            "rollback_reference": evidence["rollback_reference"], "evidence": evidence}


def record_verified_learning(promotion: dict[str, Any], lesson: str) -> dict[str, Any]:
    if not isinstance(promotion, dict) or promotion.get("status") != "PROMOTION_APPROVED":
        raise ValueError("Only a fully verified and promoted change can become reusable learning.")
    clean = str(lesson).strip()
    if not clean:
        raise ValueError("A non-empty lesson is required.")
    return {"status": "VERIFIED_LEARNING_RECORDED", "lesson": clean,
            "source": "QA-verified promoted evolution",
            "rollback_reference": promotion["rollback_reference"]}
