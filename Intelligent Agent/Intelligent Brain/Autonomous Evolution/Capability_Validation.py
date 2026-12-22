"""Validate capability acceptance and regression evidence."""
CAPABILITY="Capability_Validation"
DOMAIN="Intelligent Brain"
def validate(proposal,evidence):
    if not isinstance(proposal,dict) or not isinstance(evidence,dict): raise TypeError("Dictionaries required.")
    failures=[]
    if evidence.get("exit_code")!=0: failures.append("COMMAND_EXIT_NOT_ZERO")
    if not isinstance(evidence.get("commands"),list) or not evidence["commands"]: failures.append("COMMAND_EVIDENCE_MISSING")
    checks=evidence.get("checks")
    if not isinstance(checks,list) or not checks: failures.append("CHECK_EVIDENCE_MISSING")
    elif any(not isinstance(x,dict) or x.get("status")!="PASS" for x in checks): failures.append("CHECK_FAILURE")
    if not isinstance(evidence.get("artifacts"),list) or not evidence["artifacts"]: failures.append("ARTIFACT_EVIDENCE_MISSING")
    expected=set(proposal.get("acceptance_checks",[])); observed={x.get("name") for x in checks if isinstance(x,dict)} if isinstance(checks,list) else set()
    if expected-observed: failures.append("ACCEPTANCE_CHECKS_INCOMPLETE")
    return {"capability":CAPABILITY,"domain":DOMAIN,"status":"PASS" if not failures else "FAIL","failures":failures,"execution_claimed":False}
