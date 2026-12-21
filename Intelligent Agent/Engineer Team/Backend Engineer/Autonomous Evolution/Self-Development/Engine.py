"""Self-Development: improve Backend skills and methods from recurring evidence."""
def analyze(context):
    feedback = context.get("feedback", [])
    proposals = [{"type":"method_improvement","reason":"Review recurring feedback for a Backend workflow or skill gap.","acceptance":"Documented improvement passes the Backend test suite."}] if feedback else []
    return {"capability":"Self-Development","observations":["Review task outcomes and recurring feedback."],"proposals":proposals,"evidence_references":context.get("evidence",[])}
