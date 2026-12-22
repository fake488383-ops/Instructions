"""Build an evidence-gated capability implementation plan."""
CAPABILITY="Capability_Development"
DOMAIN="Intelligent Brain"
def build_plan(proposal,assessments):
    if not isinstance(proposal,dict) or not proposal.get("capability") or not proposal.get("planned_files"): raise ValueError("Complete proposal required.")
    if not isinstance(assessments,list) or len(assessments)!=25: raise ValueError("25 assessments required.")
    names=[x.get("engineer") for x in assessments if isinstance(x,dict)]
    if len(names)!=25 or len(set(names))!=25: raise ValueError("All 25 unique Engineer assessments required.")
    applicable=[x["engineer"] for x in assessments if x.get("decision")=="APPLICABLE"]
    if proposal.get("owner") not in applicable: raise ValueError("Owner must assess APPLICABLE.")
    return {"capability":CAPABILITY,"domain":DOMAIN,"owner":proposal["owner"],"applicable_engineers":applicable,"planned_files":proposal["planned_files"],
      "sequence":["checkpoint","implement","owner_self_tests","targeted_tests","regression_tests","qa_automation","qa_testing","brain_re_audit"],
      "execution_owner":"Connected IDE AI Agent","execution_performed":False}
