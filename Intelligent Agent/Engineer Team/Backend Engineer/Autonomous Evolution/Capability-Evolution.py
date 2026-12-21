"""Capability-Evolution: discover new Backend capabilities without granting authority."""
def analyze(context):
    gaps = context.get("capability_gaps", [])
    proposals = [{"type":"new_backend_capability","name":g.strip(),"reason":"Task-relevant Backend capability gap supplied.","acceptance":"Use case, scope and reproducible validation are defined."} for g in gaps if isinstance(g,str) and g.strip()]
    return {"capability":"Capability-Evolution","observations":["New capabilities require a Backend use case and validation; they grant no permissions."],"proposals":proposals,"evidence_references":context.get("evidence",[])}
