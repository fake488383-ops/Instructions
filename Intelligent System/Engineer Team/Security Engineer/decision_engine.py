"""Build a domain assessment request for the connected agent's professional reasoning."""
def build_assessment_request(task, role, domain):
    return {
        "role": role, "domain": domain, "task": task,
        "instructions": [
            "Inspect relevant existing project files and architecture before deciding.",
            "Infer responsibilities from the Engineer title and domain; do not wait for step-by-step instructions.",
            "Independently determine relevance, analysis depth, risks, dependencies, architecture, tools, files, implementation, and validation.",
            "Own justified work within this domain; do not implement another Engineer's domain.",
            "Implement when needed and available, otherwise provide an evidence-based NO_CHANGE or BLOCKED result.",
            "Preserve working behavior and follow the supplied permission policy.",
            "Return decisions, rationale, execution outcome, checks, evidence, and unresolved risks."
        ],
        "decision_owner": "connected IDE AI Agent applying this Engineer's domain expertise"
    }
