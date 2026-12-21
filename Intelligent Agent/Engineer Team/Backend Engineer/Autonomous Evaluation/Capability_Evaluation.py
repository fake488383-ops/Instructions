"""Evaluate Backend capability coverage and validation state."""
def evaluate(context):
    capabilities=context.get("capabilities",[])
    gaps=context.get("capability_gaps",[])
    return {"evaluation":"Capability","status":"REVIEW_REQUIRED" if capabilities or gaps else "INSUFFICIENT_EVIDENCE","capabilities":capabilities,"gaps":gaps,"evidence":context.get("evidence",[])}