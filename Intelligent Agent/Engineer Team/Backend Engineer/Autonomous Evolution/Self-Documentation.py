"""Self-Documentation: identify Backend documentation that should be created or refreshed.

This capability proposes documentation work; it does not modify project files.
"""
def analyze(context):
    task = str(context.get("task", "")).strip()
    evidence = context.get("evidence", [])
    proposals = []
    if task or evidence:
        proposals.append({
            "type": "documentation_update",
            "scope": "Backend APIs, modules, configuration, data contracts and operational behavior touched by this task",
            "reason": "Keep technical documentation aligned with verified Backend implementation changes.",
            "acceptance": "Documentation matches the implemented behavior, includes relevant usage/examples, and contains no unsupported claims.",
            "requires_verified_implementation": True
        })
    return {
        "capability": "Self-Documentation",
        "observations": [
            "Document only behavior confirmed by code or tests.",
            "Update relevant existing documentation instead of creating duplicate documents."
        ],
        "proposals": proposals,
        "evidence_references": evidence
    }
}
