"""Adaptive-Intelligence: adapt Backend methods to changed constraints."""
def analyze(context):
    constraints = context.get("constraints", [])
    proposals = [{"type":"adaptation_review","reason":"Review Backend approach against changed constraints.","acceptance":"Approach satisfies applicable constraints and tests."}] if constraints else []
    return {"capability":"Adaptive-Intelligence","observations":["Check fit between current methods, requirements and constraints."],"proposals":proposals,"evidence_references":context.get("evidence",[])}
