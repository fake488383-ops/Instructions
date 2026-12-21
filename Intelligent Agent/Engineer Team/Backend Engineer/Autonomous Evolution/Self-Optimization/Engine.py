"""Self-Optimization: propose measurable Backend performance improvements."""
def analyze(context):
    state = context.get("backend_state", {})
    metrics = state.get("metrics", {}) if isinstance(state,dict) else {}
    proposals = [{"type":"optimization_candidate","reason":"Use baseline metrics to locate a measurable bottleneck.","acceptance":"Before/after measurements improve without regression."}] if metrics else []
    return {"capability":"Self-Optimization","observations":["Never claim performance gains without a baseline."],"proposals":proposals,"evidence_references":context.get("evidence",[])}
