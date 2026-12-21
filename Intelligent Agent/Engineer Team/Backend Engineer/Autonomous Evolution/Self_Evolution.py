"""Propose additions or upgrades to Backend capabilities."""
def analyze(context):
    gaps=context.get("capability_gaps",[]) or context.get("missing_capabilities",[])
    requests=context.get("new_capability_requests",[])
    proposals=[]
    if gaps or requests: proposals.append({"type":"capability_evolution","gaps":gaps,"requests":requests,"reason":"Propose relevant new or improved Backend capabilities for validation."})
    return {"capability":"Self-Evolution","proposals":proposals,"evidence":context.get("evidence",[])}