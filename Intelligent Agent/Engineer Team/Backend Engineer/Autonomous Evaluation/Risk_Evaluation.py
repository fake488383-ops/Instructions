"""Evaluate Backend technical and operational risks."""
def evaluate(context):
    risks=context.get("risks",[])
    return {"evaluation":"Risk","status":"REVIEW_REQUIRED" if risks else "INSUFFICIENT_EVIDENCE","risks":risks,"evidence":context.get("evidence",[])}