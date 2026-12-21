"""Backend Autonomous Evolution coordinator with persistent, evidence-based memory.

This module analyzes and records outcomes. It does not autonomously edit source
code, change permissions, install tools or claim a capability is executable.
Those actions remain with the connected IDE Agent and Backend runtime controls.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODULES = (
    "Self-Automation", "Self-Learning", "Self-Adaptation",
    "Self-Optimization", "Self-Correction", "Self-Evolution",
    "Self-Experience-Learning", "Self-Documentation",
    "Self-Architecture-Improvement",
)


def _load_module(name):
    path = ROOT / (name + ".py")
    spec = importlib.util.spec_from_file_location("evolution_" + name.lower().replace("-", "_"), path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load capability: " + name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run(capability, context):
    result = _load_module(capability).analyze(dict(context))
    if not isinstance(result, dict) or result.get("capability") != capability:
        raise RuntimeError("Invalid capability result: " + capability)
    return result


def _memory_store(database_path=None):
    module = _load_module("Memory")
    return module.MemoryStore(database_path)


def _record_completed_data(store, context):
    completed = context.get("completed_outcome")
    saved = {"experience": False, "lessons": 0, "performance": False}
    if not isinstance(completed, dict):
        return saved
    task = context.get("task")
    outcome = completed.get("outcome")
    status = completed.get("status")
    if not isinstance(task, str) or not task.strip() or not isinstance(outcome, str) or not outcome.strip():
        raise ValueError("completed_outcome requires task and outcome text")
    if status not in {"PASS", "FAIL", "PARTIAL", "NO_CHANGE", "BLOCKED"}:
        raise ValueError("completed_outcome.status must be PASS, FAIL, PARTIAL, NO_CHANGE or BLOCKED")
    experience_id = store.record_experience(
        task, outcome, status,
        evidence=completed.get("evidence", []),
        metadata={"domain": "Backend", "task_id": context.get("task_id")}
    )
    saved["experience"] = True
    for item in context.get("validated_lessons", []):
        if not isinstance(item, dict) or item.get("verified") is not True:
            continue
        store.record_lesson(
            item.get("lesson", ""), item.get("evidence", []),
            source_experience_id=experience_id, verified=True,
            metadata={"domain": "Backend"}
        )
        saved["lessons"] += 1
    metrics = context.get("performance_metrics")
    if isinstance(metrics, dict) and metrics:
        store.record_performance(task, metrics)
        saved["performance"] = True
    return saved


def run_evolution(context):
    """Analyze a Backend task using relevant memory and persist supplied verified outcomes."""
    if not isinstance(context, dict):
        raise TypeError("context must be a dictionary")
    if not context.get("task") and not context.get("evidence"):
        raise ValueError("context requires task or evidence")
    if context.get("domain", "Backend") != "Backend":
        raise ValueError("Backend Autonomous Evolution cannot process another domain")

    store = _memory_store(context.get("memory_path"))
    working = dict(context)
    if "memory_context" not in working:
        working["memory_context"] = store.get_context(limit=int(context.get("memory_limit", 5)))
    saved = _record_completed_data(store, working)

    results = [_run(capability, working) for capability in MODULES]
    validator_context = dict(working)
    validator_context["module_results"] = results
    validation = _run("Self-Validation", validator_context).get("validation", {})
    valid = validation.get("valid") is True
    proposals = any(item.get("proposals") for item in results)
    counts = store.counts()
    return {
        "domain": "Backend",
        "status": "REJECTED" if not valid else ("PROPOSALS_READY_FOR_ENGINEER_REVIEW" if proposals else "NO_CHANGE"),
        "modules_executed": list(MODULES) + ["Self-Validation"],
        "results": results,
        "validation": validation,
        "memory": {"saved_this_run": saved, "record_counts": counts, "database_location": str(store.database_path)},
        "capability_expansion": {
            "proposals_only": True,
            "verified_registry": "Backend Engineer/Identity/Capabilities.json",
            "registration_runtime": "Backend Engineer/Runtime/Engine.py:register_discovered_capability",
            "requirement": "A connected agent must implement and test any new executable capability before registering it as VERIFIED."
        },
        "execution_boundary": "ANALYSIS_AND_EVIDENCE_BACKED_MEMORY_ONLY_CONNECTED_AGENT_PERFORMS_AUTHORIZED_IMPLEMENTATION",
    }
}
