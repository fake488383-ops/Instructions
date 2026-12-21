"""Run direct-file Backend evaluation modules and consolidate their findings."""
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parent
MODULES=("Performance_Evaluation","Capability_Evaluation","Quality_Evaluation","Risk_Evaluation","Self_Evaluation")
def run_evaluation(context):
    if not isinstance(context,dict): raise TypeError("context must be a dictionary")
    results=[]
    for name in MODULES:
        path=ROOT/(name+".py")
        spec=importlib.util.spec_from_file_location("backend_evaluation_"+name,path)
        if spec is None or spec.loader is None: raise RuntimeError("Cannot load evaluation: "+name)
        module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        results.append(module.evaluate(dict(context)))
    return {"domain":"Backend","evaluations":results,"status":"EVIDENCE_REVIEW_REQUIRED" if any(x["status"]=="REVIEW_REQUIRED" for x in results) else "INSUFFICIENT_EVIDENCE","execution_boundary":"EVALUATION_ONLY_NO_AUTOMATIC_PROJECT_CHANGES"}