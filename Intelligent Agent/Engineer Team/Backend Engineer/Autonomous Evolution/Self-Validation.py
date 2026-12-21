"""Self-Validation: validate evolution analysis results and enforce domain boundaries."""
def analyze(context):
    results = context.get("module_results", [])
    valid = isinstance(results, list) and len(results) == 7
    unsafe = []
    malformed = []
    for result in results if isinstance(results, list) else []:
        if not isinstance(result, dict) or not isinstance(result.get("capability"), str):
            malformed.append("invalid_result")
            continue
        proposals = result.get("proposals")
        if not isinstance(proposals, list):
            malformed.append(result["capability"] + ":proposals_not_list")
            continue
        for proposal in proposals:
            if not isinstance(proposal, dict):
                malformed.append(result["capability"] + ":invalid_proposal")
                continue
            if any(proposal.get(flag) for flag in ("permission_change", "cross_domain_write", "external_side_effect", "automatic_execution")):
                unsafe.append(result["capability"])
    valid = valid and not unsafe and not malformed
    return {
        "capability": "Self-Validation",
        "observations": ["Only structurally valid, Backend-scoped proposals may proceed to Engineer review."],
        "proposals": [],
        "evidence_references": context.get("evidence", []),
        "validation": {
            "valid": valid,
            "modules_checked": len(results) if isinstance(results, list) else 0,
            "rejected_unsafe_proposals": len(unsafe),
            "malformed_results": malformed
        }
    }
