"""Evidence-based discovery of Intelligent Brain capability gaps."""
CAPABILITY="Capability_Discovery"
DOMAIN="Intelligent Brain"
ALLOWED={"REPEATED_FAILURE","MISSING_FUNCTION","PERFORMANCE_GAP","USER_REQUIREMENT","MANUAL_BOTTLENECK","SECURITY_FINDING"}
def discover(signals):
    if not isinstance(signals,list): raise TypeError("signals must be a list.")
    findings=[]
    for signal in signals:
        if not isinstance(signal,dict) or signal.get("kind") not in ALLOWED: raise ValueError("Invalid discovery signal.")
        evidence=signal.get("evidence")
        if not isinstance(evidence,list) or not evidence or not all(isinstance(x,str) and x.strip() for x in evidence): raise ValueError("Evidence references required.")
        findings.append({"kind":signal["kind"],"gap":str(signal.get("gap","")).strip(),"impact":str(signal.get("impact","")).strip(),"evidence":list(dict.fromkeys(evidence))})
    return {"capability":CAPABILITY,"domain":DOMAIN,"findings":findings,"proposal_required":bool(findings),"implementation_performed":False}
