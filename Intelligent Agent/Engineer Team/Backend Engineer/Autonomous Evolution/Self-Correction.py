"""Self-Correction: diagnose evidenced defects and propose regression-safe fixes."""
def analyze(context):
    failures = context.get("failures", [])
    proposals = [{"type":"root_cause_correction","reason":"Analyze supplied failure evidence and identify a Backend-owned root cause.","acceptance":"Root cause is evidenced and regression tests pass."}] if failures else []
    return {"capability":"Self-Correction","observations":["Do not hide failures; use root-cause analysis."],"proposals":proposals,"evidence_references":context.get("evidence",[])}
