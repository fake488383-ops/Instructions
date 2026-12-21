"""Continuous-Learning: extract sourced lessons from verified experience."""
def analyze(context):
    evidence = context.get("evidence", [])
    proposals = [{"type":"learning_candidate","reason":"Extract a reusable lesson with provenance, context and confidence.","acceptance":"Lesson source and validation status are recorded."}] if evidence else []
    return {"capability":"Continuous-Learning","observations":["Learning must be grounded in supplied sources and verified outcomes."],"proposals":proposals,"evidence_references":evidence}
