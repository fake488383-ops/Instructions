"""Autonomous Evolution for Backend Engineer; domain-specific, evidence-gated and non-self-modifying."""
from pathlib import Path
import importlib.util
import json, sqlite3

DOMAIN="Backend"
CAPABILITIES = sorted(p.stem for p in Path(__file__).resolve().parent.glob('Self-*.py'))
DOMAIN_PROFILE=["API and service behavior","business logic and data contracts","backend integration and regression","query and service performance","backend security and reliability"]
MEMORY_DB=Path(__file__).resolve().parent / "evolution_memory.sqlite3"

def _memory(context):
    completed=context.get("completed_outcome")
    if not isinstance(completed,dict): return {"saved":False,"reason":"No completed outcome supplied"}
    task=completed.get("task",context.get("task")); outcome=completed.get("outcome"); status=completed.get("status")
    if not isinstance(task,str) or not task.strip() or not isinstance(outcome,str) or not outcome.strip(): raise ValueError("Completed outcome requires task and outcome")
    if status not in {"PASS","FAIL","PARTIAL","NO_CHANGE","BLOCKED"}: raise ValueError("Invalid completion status")
    evidence=completed.get("evidence",[])
    if status=="PASS" and not evidence: raise ValueError("PASS requires reproducible evidence")
    MEMORY_DB.parent.mkdir(parents=True,exist_ok=True)
    with sqlite3.connect(str(context.get("memory_path",MEMORY_DB))) as db:
        db.execute("CREATE TABLE IF NOT EXISTS experiences(id INTEGER PRIMARY KEY,task TEXT,outcome TEXT,status TEXT,evidence TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        db.execute("CREATE TABLE IF NOT EXISTS lessons(id INTEGER PRIMARY KEY,lesson TEXT,evidence TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        db.execute("CREATE TABLE IF NOT EXISTS performance(id INTEGER PRIMARY KEY,task TEXT,metrics TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        cur=db.execute("INSERT INTO experiences(task,outcome,status,evidence) VALUES(?,?,?,?)",(task,outcome,status,json.dumps(evidence)))
        lessons=0
        for item in context.get("validated_lessons",[]):
            if isinstance(item,dict) and item.get("verified") is True and item.get("evidence"):
                db.execute("INSERT INTO lessons(lesson,evidence) VALUES(?,?)",(item.get("lesson",""),json.dumps(item["evidence"]))); lessons+=1
        metrics=context.get("performance_metrics")
        if isinstance(metrics,dict) and metrics: db.execute("INSERT INTO performance(task,metrics) VALUES(?,?)",(task,json.dumps(metrics)))
        return {"saved":True,"experience_id":cur.lastrowid,"verified_lessons_saved":lessons}


def run_capability(name, context):
    """Load and execute one domain-owned capability module by its exact filename."""
    if name not in CAPABILITIES:
        raise ValueError(f"Unknown capability: {name}")
    module_path = Path(__file__).resolve().parent / f"{name}.py"
    if not module_path.is_file():
        raise FileNotFoundError(f"Capability module missing: {module_path.name}")
    spec = importlib.util.spec_from_file_location(f"_evolution_{DOMAIN}_{name}", module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load capability module: {name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if getattr(module, "CAPABILITY", None) != name or getattr(module, "DOMAIN", None) != DOMAIN:
        raise RuntimeError(f"Capability identity/domain validation failed: {name}")
    return module.analyze(context)

def run_evolution(context):
    if not isinstance(context, dict):
        raise TypeError("context must be a dictionary")
    if context.get("domain", DOMAIN) != DOMAIN:
        raise ValueError("Cross-domain Autonomous Evolution request rejected")
    if not context.get("task") and not context.get("evidence"):
        raise ValueError("Task or evidence is required")
    selected = context.get("capabilities", CAPABILITIES)
    if not isinstance(selected, list) or not selected:
        raise ValueError("capabilities must be a non-empty list")
    if len(set(selected)) != len(selected) or any(name not in CAPABILITIES for name in selected):
        raise ValueError("Unknown or duplicate capability requested")
    results = [run_capability(name, context) for name in selected]
    valid = all(
        item.get("domain") == DOMAIN
        and item.get("capability") in selected
        and item.get("execution_claimed") is False
        for item in results
    )
    saved = _memory(context)
    return {
        "domain": DOMAIN,
        "status": "MODULES_EXECUTED" if valid else "VALIDATION_FAILED",
        "modules_executed": [item["capability"] for item in results],
        "domain_profile": DOMAIN_PROFILE,
        "results": results,
        "validation": {"valid": valid, "evidence_present": bool(context.get("evidence")), "execution_claimed": False},
        "memory": saved,
        "execution_boundary": "Capability modules perform bounded analysis and planning; connected IDE agent performs authorized implementation and actual tests."
    }
