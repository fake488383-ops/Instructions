"""Self-Adaptation: executable capability module for its Engineer's domain."""
from pathlib import Path

CAPABILITY = "Self-Adaptation"
DOMAIN = Path(__file__).resolve().parents[1].name.removesuffix(" Engineer")
PURPOSE = "Assess changes in requirements or constraints and propose safe adaptation."
REQUIRED_INPUTS = ["constraints","changed_requirements"]

def analyze(context):
    """Analyze supplied context and return a bounded, evidence-aware capability result."""
    if not isinstance(context, dict):
        raise TypeError("context must be a dictionary")
    if context.get("domain", DOMAIN) != DOMAIN:
        raise ValueError("Cross-domain capability invocation rejected")
    task = context.get("task", "")
    missing = [key for key in REQUIRED_INPUTS if key not in context]
    supplied = {key: context[key] for key in REQUIRED_INPUTS if key in context}
    evidence = context.get("evidence", [])
    observations = [PURPOSE]
    if task:
        observations.append("Task context received.")
    if supplied:
        observations.append("Capability-specific input fields received: " + ", ".join(supplied))
    if missing:
        observations.append("Additional inputs are needed before a complete assessment.")
    else:
        observations.append("Required capability inputs are present for analysis.")
    return {
        "capability": CAPABILITY,
        "domain": DOMAIN,
        "status": "READY_FOR_ANALYSIS" if not missing else "NEEDS_INPUT",
        "purpose": PURPOSE,
        "required_inputs": REQUIRED_INPUTS,
        "supplied_inputs": supplied,
        "missing_inputs": missing,
        "observations": observations,
        "evidence_references": evidence if isinstance(evidence, list) else [evidence] if evidence else [],
        "execution_claimed": False
    }
