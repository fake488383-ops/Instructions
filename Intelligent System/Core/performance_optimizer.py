"""Compare supplied benchmark measurements; does not run benchmarks."""
from typing import Any

def compare_benchmarks(before: dict[str, float], after: dict[str, float]) -> dict[str, Any]:
    metrics = {}
    for key, old in before.items():
        if key not in after: continue
        new = after[key]
        if old < 0 or new < 0: raise ValueError("Benchmark values must be non-negative")
        metrics[key] = {"before": old, "after": new, "change_percent": None if old == 0 else round((new-old)/old*100, 2)}
    return {"status": "COMPARISON_READY" if metrics else "NO_COMPARABLE_METRICS", "metrics": metrics,
            "source": "CALLER_SUPPLIED_MEASUREMENTS", "performance_claim_verified": False}
