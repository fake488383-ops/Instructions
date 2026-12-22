"""Evaluate explicitly observed active-capability health."""
CAPABILITY="Capability_Monitoring"
DOMAIN="Intelligent Brain"
def evaluate(observations):
    if not isinstance(observations,list): raise TypeError("observations must be a list.")
    results=[]
    for item in observations:
        if not isinstance(item,dict) or not item.get("capability") or not item.get("observed_at"): raise ValueError("Observation identity and timestamp required.")
        if item.get("status") not in {"HEALTHY","DEGRADED","FAILED","NOT_OBSERVED"}: raise ValueError("Invalid health status.")
        results.append({"capability":item["capability"],"status":item["status"],"evidence":item.get("evidence",[])})
    return {"capability":CAPABILITY,"domain":DOMAIN,"observations":results,"recovery_candidates":[x["capability"] for x in results if x["status"] in {"DEGRADED","FAILED"}]}
