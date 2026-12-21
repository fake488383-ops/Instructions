"""Self-Experience-Learning: turn validated outcomes into contextual reusable lessons."""
def analyze(context):
    outcomes=context.get("outcomes",[])
    proposals=[{"type":"experience_lesson","reason":"Convert completed-task outcomes into contextual lessons with provenance and applicability boundaries.","acceptance":"Lesson separates facts from assumptions and defines review conditions."}] if outcomes else []
    return {"capability":"Self-Experience-Learning","observations":["Retain only reusable, evidence-backed experience."],"proposals":proposals,"evidence_references":context.get("evidence",[])}
