"""Identify evidence-backed ways for the Backend Engineer to improve its methods."""
def analyze(context):
    gaps=context.get("capability_gaps",[]) or context.get("gaps",[])
    failures=context.get("failures",[])
    proposals=[]
    if gaps: proposals.append({"type":"development","items":gaps,"reason":"Address identified Backend capability gaps."})
    if failures: proposals.append({"type":"workflow_improvement","items":failures,"reason":"Use failure evidence to improve future execution."})
    return {"capability":"Self-Development","proposals":proposals,"evidence":context.get("evidence",[])}