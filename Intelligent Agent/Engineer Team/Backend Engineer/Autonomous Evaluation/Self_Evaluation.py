"""Produce an overall Backend self-evaluation from available evidence."""
def evaluate(context):
    scores=context.get("evaluation_scores",{})
    findings=context.get("findings",[])
    return {"evaluation":"Self","status":"REVIEW_REQUIRED" if scores or findings else "INSUFFICIENT_EVIDENCE","scores":scores,"findings":findings,"evidence":context.get("evidence",[])}