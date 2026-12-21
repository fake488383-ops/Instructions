"""Backend Autonomous Evolution orchestrator; produces proposals only, never applies them."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODULES = (
    "Self-Development",
    "Continuous-Learning",
    "Adaptive-Intelligence",
    "Self-Optimization",
    "Self-Correction",
    "Capability-Evolution",
    "Experience-Intelligence",
)

def _run(capability, context):
    path = ROOT / f"{capability}.py"
    spec = importlib.util.spec_from_file_location(
        "evolution_" + capability.lower().replace("-", "_"), path
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load capability: " + capability)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.analyze(dict(context))
    if not isinstance(result, dict) or result.get("capability") != capability:
        raise RuntimeError("Invalid capability result: " + capability)
    return result

def run_evolution(context):
    if not isinstance(context, dict):
        raise TypeError("context must be a dictionary")
    if not context.get("task") and not context.get("evidence"):
        raise ValueError("context requires task or evidence")
    results = [_run(capability, context) for capability in MODULES]
    validator_context = dict(context)
    validator_context["module_results"] = results
    validation = _run("Self-Validation", validator_context)
    valid = validation.get("validation", {}).get("valid") is True
    proposals = any(item.get("proposals") for item in results)
    return {
        "domain": "Backend",
        "status": "REJECTED" if not valid else (
            "PROPOSALS_READY_FOR_ENGINEER_REVIEW" if proposals else "NO_CHANGE"
        ),
        "modules_executed": list(MODULES) + ["Self-Validation"],
        "results": results,
        "validation": validation.get("validation", {}),
        "execution_boundary": "PROPOSALS_ONLY_CONNECTED_AGENT_PERFORMS_AUTHORIZED_CHANGES",
    }
