"""Self-Validation: reject unsafe, unsupported or malformed evolution proposals."""
def analyze(context):
    results=context.get("module_results",[])
    valid=all(isinstance(x,dict) and x.get("capability") and isinstance(x.get("proposals"),list) for x in results)
    unsafe=[p for x in results for p in x.get("proposals",[]) if p.get("permission_change") or p.get("cross_domain_write") or p.get("external_side_effect")]
    valid=valid and not unsafe
    return {"capability":"Self-Validation","observations":["Validate evidence, Backend ownership, testability and safety boundaries."],"proposals":[],"evidence_references":context.get("evidence",[]),"validation":{"valid":valid,"rejected_unsafe_proposals":len(unsafe),"modules_checked":len(results)}}
