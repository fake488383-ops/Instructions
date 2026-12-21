"""Evaluate Backend performance using supplied measurements and evidence."""
def evaluate(context):
    metrics=context.get("performance_metrics",{})
    return {"evaluation":"Performance","status":"REVIEW_REQUIRED" if metrics else "INSUFFICIENT_EVIDENCE","metrics":metrics,"evidence":context.get("evidence",[]),"findings":context.get("performance_findings",[])}