"""Coordinate direct-file Backend Autonomous Evolution capabilities; proposals only."""
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parent
MODULES=("Self_Development","Self_Learning","Self_Adaptation","Self_Optimization","Self_Correction","Self_Evolution","Self_Reflection")
def _run(name,context):
    path=ROOT/(name+".py")
    spec=importlib.util.spec_from_file_location("backend_evolution_"+name,path)
    if spec is None or spec.loader is None: raise RuntimeError("Cannot load capability: "+name)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    result=module.analyze(dict(context))
    if not isinstance(result,dict) or not isinstance(result.get("proposals"),list): raise RuntimeError("Invalid result: "+name)
    return result
def run_evolution(context):
    if not isinstance(context,dict): raise TypeError("context must be a dictionary")
    if not context.get("task") and not context.get("evidence"): raise ValueError("context requires task or evidence")
    results=[_run(name,context) for name in MODULES]
    validation=_run("Self_Validation",{**context,"module_results":results}).get("validation",{})
    valid=validation.get("valid") is True
    proposals=any(item["proposals"] for item in results)
    return {"domain":"Backend","status":"REJECTED" if not valid else ("PROPOSALS_READY_FOR_ENGINEER_REVIEW" if proposals else "NO_CHANGE"),"modules_executed":list(MODULES)+["Self_Validation"],"results":results,"validation":validation,"execution_boundary":"PROPOSALS_ONLY_CONNECTED_AGENT_PERFORMS_AUTHORIZED_CHANGES"}