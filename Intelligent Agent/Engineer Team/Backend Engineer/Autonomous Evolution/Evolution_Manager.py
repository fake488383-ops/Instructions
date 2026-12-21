"""Autonomous Evolution for Backend Engineer; domain-specific, evidence-gated and non-self-modifying."""
from pathlib import Path
import importlib.util
import json, sqlite3

DOMAIN="Backend"
CAPABILITIES=["Self-Testing","Self-Debugging","Self-Code-Review","Self-Refactoring","Self-Training","Self-Learning","Self-Experience-Learning","Self-Adaptation","Self-Optimization","Self-Correction","Self-Validation","Self-Automation","Self-Evolution","Self-Planning","Self-Prioritization","Self-Parallelization","Self-Context-Management","Self-Tool-Selection","Self-Execution","Self-Error-Recovery","Self-Dependency-Analysis","Self-Fast-Execution","Self-Workflow-Optimization","Self-Bottleneck-Detection","Self-Task-Decomposition","Self-Workload-Balancing","Self-Queue-Optimization","Self-Duplicate-Work-Prevention","Self-Decision-Optimization","Self-Root-Cause-Analysis","Self-Pattern-Recognition","Self-Anomaly-Detection","Self-Requirement-Analysis","Self-Conflict-Detection","Self-Alternative-Generation","Self-Tradeoff-Analysis","Self-Predictive-Analysis","Self-Regression-Prevention","Self-Edge-Case-Detection","Self-Compatibility-Checking","Self-Consistency-Checking","Self-Change-Impact-Analysis","Self-Risk-Prediction","Self-Knowledge-Management","Self-Lesson-Extraction","Self-Skill-Gap-Detection","Self-Capability-Discovery","Self-Capability-Validation","Self-Feedback-Integration","Self-Performance-Tracking","Self-Improvement-Prioritization"]
DOMAIN_PROFILE=["API and service behavior","business logic and data contracts","backend integration and regression","query and service performance","backend security and reliability"]
CAPABILITY_GUIDANCE={"Self-Testing":"Create domain-specific unit, integration, regression and acceptance test plans; never claim execution without test-run evidence.","Self-Debugging":"Analyze supplied errors, logs and reproduction steps; propose evidence-linked root causes and bounded fixes.","Self-Code-Review":"Review supplied changes for correctness, security, reliability and domain conventions; report findings with evidence.","Self-Refactoring":"Identify behavior-preserving refactors inside this Engineer's domain, with test and rollback requirements.","Self-Training":"Identify skill gaps and propose focused training using trusted references and verifiable exercises.","Self-Learning":"Reuse only verified, context-relevant lessons and identify evidence-backed learning candidates.","Self-Experience-Learning":"Analyze previous outcomes and feedback to identify repeatable patterns, separating facts from assumptions.","Self-Adaptation":"Propose domain-safe adaptation to changed requirements, dependencies or runtime conditions.","Self-Optimization":"Propose measurable domain-specific performance/resource improvements with baseline and target.","Self-Correction":"Identify failures or inconsistencies and propose bounded corrective actions with regression checks.","Self-Validation":"Check capability outputs for evidence, correctness, domain boundaries and unsupported success claims.","Self-Automation":"Identify repeatable workflows suitable for safe automation, including preconditions and failure handling.","Self-Evolution":"Turn validated learning into prioritized capability-improvement proposals; never self-modify source code.","Self-Planning":"Break the assigned domain task into ordered, bounded steps with dependencies, acceptance checks and a minimal execution path.","Self-Prioritization":"Rank domain actions by impact, urgency, risk and dependency; do high-value unblocked work first.","Self-Parallelization":"Identify independent domain work that can safely run concurrently; declare shared-file conflicts and serialize dependent changes.","Self-Context-Management":"Load and retain only task-relevant domain context; summarize evidence and decisions instead of replaying full history.","Self-Tool-Selection":"Select the smallest suitable already-available tool set for the domain task; explain capability fit and fallback.","Self-Execution":"Prepare and carry out authorized domain actions through the connected IDE agent; respect workspace permissions and report actual results only.","Self-Error-Recovery":"Classify failures, preserve diagnostics, attempt bounded safe recovery and retry only when preconditions are met.","Self-Dependency-Analysis":"Map internal/external dependencies, versions, prerequisites and blockers before changes; sequence work to avoid avoidable waiting.","Self-Fast-Execution":"Reduce unnecessary steps and choose the shortest safe execution path; preserve required checks and evidence.","Self-Workflow-Optimization":"Continuously identify and improve repeatable workflows within this Engineer's domain.","Self-Bottleneck-Detection":"Detect domain workflow, dependency, resource or processing bottlenecks using observable evidence.","Self-Task-Decomposition":"Split complex domain tasks into small, independently verifiable work units with clear dependencies.","Self-Workload-Balancing":"Balance domain work across available authorized capacity without exceeding ownership or resource limits.","Self-Queue-Optimization":"Prioritize and sequence pending domain work to reduce idle time and dependency waits.","Self-Duplicate-Work-Prevention":"Detect overlapping work and reuse existing results instead of repeating equivalent actions.","Self-Decision-Optimization":"Compare viable domain actions using evidence, constraints, impact and risk; explain the selected trade-off.","Self-Root-Cause-Analysis":"Trace observed failures to evidence-supported underlying causes rather than treating symptoms.","Self-Pattern-Recognition":"Identify recurring domain patterns from current evidence and verified historical outcomes.","Self-Anomaly-Detection":"Detect unusual domain behavior against explicit baselines or expected constraints.","Self-Requirement-Analysis":"Extract domain requirements, acceptance criteria, assumptions, omissions and ambiguities.","Self-Conflict-Detection":"Identify conflicting requirements, decisions, dependencies or concurrent changes before implementation.","Self-Alternative-Generation":"Generate multiple feasible domain solutions with their prerequisites and consequences.","Self-Tradeoff-Analysis":"Compare alternatives across quality, speed, cost, complexity, security and maintainability where relevant.","Self-Predictive-Analysis":"Forecast plausible domain risks or capacity issues from evidence; label forecasts as estimates, not facts.","Self-Regression-Prevention":"Identify regression exposure and require targeted regression checks for affected behavior.","Self-Edge-Case-Detection":"Identify boundary conditions, unusual inputs and failure scenarios relevant to the domain.","Self-Compatibility-Checking":"Check relevant runtime, platform, version, interface and dependency compatibility.","Self-Consistency-Checking":"Check domain artifacts and outputs for internal consistency with approved requirements and conventions.","Self-Change-Impact-Analysis":"Map likely affected domain components, interfaces, tests and downstream dependencies before changing.","Self-Risk-Prediction":"Identify plausible risks, triggers, severity and mitigations from available evidence.","Self-Knowledge-Management":"Organize domain knowledge with provenance, scope, confidence and retrieval-friendly summaries.","Self-Lesson-Extraction":"Extract reusable lessons from completed outcomes and retain only supported conclusions.","Self-Skill-Gap-Detection":"Identify skills or knowledge gaps that block or reduce quality of the assigned domain task.","Self-Capability-Discovery":"Discover relevant domain capabilities from trusted available sources without assuming they are verified.","Self-Capability-Validation":"Validate discovered capabilities with reproducible checks before marking them verified or reusable.","Self-Feedback-Integration":"Convert relevant user, QA and runtime feedback into traceable domain improvement actions.","Self-Performance-Tracking":"Track measurable domain outcomes against a stated baseline and target where metrics are available.","Self-Improvement-Prioritization":"Rank improvement opportunities by expected benefit, evidence, effort, risk and domain relevance."}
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
