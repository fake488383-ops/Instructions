"""Dependency-aware task plan validation and ordering."""
from typing import Any

def build_plan(subtasks: list[dict[str, Any]]) -> dict[str, Any]:
    by_id = {str(x.get("id", "")): x for x in subtasks}
    if not subtasks or "" in by_id or len(by_id) != len(subtasks):
        raise ValueError("Subtasks must have unique non-empty IDs")
    indegree = {key: 0 for key in by_id}; children = {key: [] for key in by_id}
    for key, item in by_id.items():
        for dep in item.get("dependencies", []):
            if dep not in by_id: raise ValueError(f"Unknown dependency: {dep}")
            children[dep].append(key); indegree[key] += 1
    ready = sorted(k for k, n in indegree.items() if n == 0); ordered = []
    while ready:
        key = ready.pop(0); ordered.append(key)
        for child in sorted(children[key]):
            indegree[child] -= 1
            if indegree[child] == 0: ready.append(child); ready.sort()
    if len(ordered) != len(by_id): raise ValueError("Dependency cycle detected")
    return {"status": "PLAN_VALIDATED", "execution_order": ordered,
            "steps": [{"id": k, **by_id[k]} for k in ordered]}
