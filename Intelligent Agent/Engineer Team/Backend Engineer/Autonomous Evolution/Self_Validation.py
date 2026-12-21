"""Validate the structure and safety boundaries of evolution proposals."""
def analyze(context):
    results=context.get("module_results",[])
    invalid=[]
    for item in results:
        if not isinstance(item,dict) or not isinstance(item.get("proposals"),list):
            invalid.append("invalid_result_shape"); continue
        for proposal in item["proposals"]:
            if not isinstance(proposal,dict): invalid.append("invalid_proposal")
            elif any(proposal.get(flag) for flag in ("permission_change","cross_domain_write","external_side_effect")):
                invalid.append("forbidden_side_effect")
    return {"capability":"Self-Validation","proposals":[],"validation":{"valid":not invalid,"issues":invalid},"evidence":context.get("evidence",[])}