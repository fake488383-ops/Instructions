"""Self-Evolution: identify justified Backend capability gaps for agent-led expansion."""
def analyze(context):
    gaps = context.get("capability_gaps", [])
    if not isinstance(gaps, list):
        raise TypeError("capability_gaps must be a list")
    proposals = [
        {
            "type": "new_backend_capability",
            "name": gap.strip(),
            "reason": "A task-relevant Backend capability gap was supplied for review.",
            "acceptance": "The connected agent defines the use case, implements the capability, runs reproducible tests and registers evidence."
        }
        for gap in gaps if isinstance(gap, str) and gap.strip()
    ]
    return {
        "capability": "Self-Evolution",
        "observations": ["Capability discovery does not itself create executable code or grant permissions."],
        "proposals": proposals,
        "evidence_references": context.get("evidence", [])
    }
