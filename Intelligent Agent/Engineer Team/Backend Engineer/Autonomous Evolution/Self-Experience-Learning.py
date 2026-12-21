"""Self-Experience-Learning: analyze previous Backend task experiences."""
def analyze(context):
    memory = context.get("memory_context", {})
    experiences = memory.get("experiences", []) if isinstance(memory, dict) else []
    outcomes = context.get("outcomes", [])
    proposals = []
    if experiences or outcomes:
        proposals.append({
            "type": "experience_pattern_analysis",
            "experience_count": len(experiences) + len(outcomes),
            "reason": "Compare previous task outcomes to identify reusable Backend patterns and failure causes.",
            "acceptance": "Any resulting lesson is stored only after independent validation evidence is supplied."
        })
    return {
        "capability": "Self-Experience-Learning",
        "observations": ["Experiences are evidence records; they are not treated as verified lessons automatically."],
        "proposals": proposals,
        "evidence_references": context.get("evidence", [])
    }
