"""Self-Automation: automate repeatable Backend workflows within approved boundaries."""
def analyze(context):
    candidates=context.get("automation_candidates",[])
    proposals=[{"type":"workflow_automation","reason":"Assess a repeatable Backend workflow for safe automation.","acceptance":"Automation has defined inputs, bounded permissions, tests and a rollback path."}] if candidates else []
    return {"capability":"Self-Automation","observations":["Automation must preserve authorization, observability and human-defined boundaries."],"proposals":proposals,"evidence_references":context.get("evidence",[])}
