"""Self-Architecture-Improvement: assess Backend architecture and propose evidence-based improvements.

This capability stays within the Backend domain and does not apply architecture
changes itself.
"""
def analyze(context):
    state = context.get("backend_state", {})
    architecture = state.get("architecture", {}) if isinstance(state, dict) else {}
    evidence = context.get("evidence", [])
    findings = architecture.get("findings", []) if isinstance(architecture, dict) else []
    proposals = []
    for finding in findings:
        if not isinstance(finding, dict) or not finding.get("evidence"):
            continue
        proposals.append({
            "type": "backend_architecture_improvement",
            "finding": finding,
            "acceptance": "The change improves a stated Backend quality attribute and passes relevant tests without breaking contracts.",
            "scope": "Backend domain only",
            "requires_review_and_validation": True
        })
    return {
        "capability": "Self-Architecture-Improvement",
        "observations": [
            "Assess Backend structure, module boundaries, dependencies, interfaces and maintainability.",
            "Do not take ownership of UI, database-platform, DevOps or cross-domain architecture decisions.",
            "Do not propose structural changes without concrete evidence and a measurable benefit."
        ],
        "proposals": proposals,
        "evidence_references": evidence
    }
}
