"""Create owner-routed recovery plans for Brain capabilities."""
CAPABILITY="Capability_Recovery"
DOMAIN="Intelligent Brain"
def plan(capability,failure_evidence,previous_strategy=""):
    if not isinstance(capability,str) or not capability.strip(): raise ValueError("Capability required.")
    if not isinstance(failure_evidence,dict) or not failure_evidence.get("summary") or not failure_evidence.get("artifacts"): raise ValueError("Failure evidence required.")
    return {"capability":CAPABILITY,"domain":DOMAIN,"target":capability,"failure_evidence":failure_evidence,"avoid_strategy":previous_strategy,
      "steps":["preserve_checkpoint","diagnose_root_cause","route_to_owner","prepare_reversible_repair","owner_self_test","regression_test","independent_qa","brain_re_audit"],"execution_claimed":False}
