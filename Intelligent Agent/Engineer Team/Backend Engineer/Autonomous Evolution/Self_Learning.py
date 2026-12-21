"""Extract reusable learning candidates from task outcomes and feedback."""
def analyze(context):
    lessons=context.get("lessons",[]) or context.get("feedback",[])
    outcomes=context.get("outcomes",[])
    proposals=[]
    if lessons or outcomes: proposals.append({"type":"learning","lessons":lessons,"outcomes":outcomes,"reason":"Review task outcomes and retain only reusable, evidenced lessons."})
    return {"capability":"Self-Learning","proposals":proposals,"evidence":context.get("evidence",[])}