"""Identify evidence-backed Backend workflow and performance optimizations."""
def analyze(context):
    bottlenecks=context.get("bottlenecks",[]) or context.get("performance_issues",[])
    proposals=[]
    if bottlenecks: proposals.append({"type":"optimization","items":bottlenecks,"reason":"Investigate measured bottlenecks and propose targeted improvements."})
    return {"capability":"Self-Optimization","proposals":proposals,"evidence":context.get("evidence",[])}