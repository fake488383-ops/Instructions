"""Turn prior Backend experience into reviewable learning candidates."""
def analyze(context):
    experiences=context.get("experiences",[]) or context.get("past_tasks",[])
    proposals=[]
    if experiences: proposals.append({"type":"experience_review","items":experiences,"reason":"Extract reusable patterns while preserving source and limitations."})
    return {"capability":"Self-Reflection","proposals":proposals,"evidence":context.get("evidence",[])}