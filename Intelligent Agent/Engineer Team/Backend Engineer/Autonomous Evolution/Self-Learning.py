"""Self-Learning: reuse validated lessons from persistent Backend memory."""
def analyze(context):
    memory = context.get("memory_context", {})
    lessons = memory.get("lessons", []) if isinstance(memory, dict) else []
    proposals = []
    if lessons:
        proposals.append({
            "type": "apply_verified_lessons",
            "lesson_ids": [item.get("id") for item in lessons if item.get("id") is not None],
            "reason": "Review verified lessons from previous Backend tasks for relevance to the current task.",
            "acceptance": "Only applicable, evidence-backed lessons are used and no permission boundary is changed."
        })
    elif context.get("evidence"):
        proposals.append({
            "type": "learning_candidate",
            "reason": "Extract a reusable lesson from supplied evidence and validate it before saving.",
            "acceptance": "Lesson has provenance, validation evidence, context and confidence."
        })
    return {
        "capability": "Self-Learning",
        "observations": ["Only validated lessons are automatically offered for reuse."],
        "proposals": proposals,
        "evidence_references": context.get("evidence", [])
    }
