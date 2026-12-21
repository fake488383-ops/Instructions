"""Self-Optimization: propose measurable Backend performance improvements."""
def analyze(context):
    state = context.get("backend_state", {})
    metrics = state.get("metrics", {}) if isinstance(state, dict) else {}
    memory = context.get("memory_context", {})
    history = memory.get("performance", []) if isinstance(memory, dict) else []
    historical_metrics = history[0].get("metrics", {}) if history and isinstance(history[0], dict) else {}
    baseline = metrics or historical_metrics
    proposals = [{
        "type": "optimization_candidate",
        "reason": "Use current or historical Backend performance measurements to identify a measurable bottleneck.",
        "baseline": baseline,
        "acceptance": "Before/after measurements improve without functional, reliability or security regression."
    }] if baseline else []
    return {
        "capability": "Self-Optimization",
        "observations": ["Never claim performance gains without a recorded baseline."],
        "proposals": proposals,
        "evidence_references": context.get("evidence", [])
    }
