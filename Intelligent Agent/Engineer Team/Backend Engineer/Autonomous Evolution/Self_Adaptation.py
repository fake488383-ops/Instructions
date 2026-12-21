"""Suggest safe adjustments when Backend context or constraints change."""
def analyze(context):
    changes=context.get("changed_constraints",[]) or context.get("environment_changes",[])
    proposals=[]
    if changes: proposals.append({"type":"adaptation","changes":changes,"reason":"Adjust Backend methods to the changed context after engineer review."})
    return {"capability":"Self-Adaptation","proposals":proposals,"evidence":context.get("evidence",[])}