"""Identify correction candidates from Backend defects and failed checks."""
def analyze(context):
    failures=context.get("failures",[]) or context.get("defects",[])
    proposals=[]
    if failures: proposals.append({"type":"correction","items":failures,"reason":"Find root causes and propose authorized corrections with regression tests."})
    return {"capability":"Self-Correction","proposals":proposals,"evidence":context.get("evidence",[])}