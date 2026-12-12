"""Approval-gated, evidence-backed improvement proposal helper."""
from typing import Any

def propose_improvement(problem: str, evidence: list[str], expected_benefit: str, risk: str = "LOW") -> dict[str, Any]:
    if not problem.strip() or not expected_benefit.strip(): raise ValueError("Problem and expected benefit are required")
    if not evidence: return {"status": "INSUFFICIENT_EVIDENCE", "proposal": None}
    return {"status": "PROPOSAL_ONLY", "proposal": {"problem": problem, "evidence": evidence,
            "expected_benefit": expected_benefit, "risk": risk.upper()},
            "requires_user_approval": True, "safety_policy_changes_allowed": False, "changes_applied": False}
