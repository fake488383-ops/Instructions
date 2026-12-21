"""Autonomous Evolution for Backend Engineer; domain-specific, evidence-gated and non-self-modifying."""
from pathlib import Path
import json, sqlite3

DOMAIN="Backend"
CAPABILITIES=["Self-Testing","Self-Debugging","Self-Code-Review","Self-Refactoring","Self-Training","Self-Learning","Self-Experience-Learning","Self-Adaptation","Self-Optimization","Self-Correction","Self-Validation","Self-Automation","Self-Evolution","Self-Planning","Self-Prioritization","Self-Parallelization","Self-Context-Management","Self-Tool-Selection","Self-Execution","Self-Error-Recovery","Self-Dependency-Analysis"]
DOMAIN_PROFILE=["API and service behavior","business logic and data contracts","backend integration and regression","query and service performance","backend security and reliability"]
CAPABILITY_GUIDANCE={"Self-Testing":"Create domain-specific unit, integration, regression and acceptance test plans; never claim execution without test-run evidence.","Self-Debugging":"Analyze supplied errors, logs and reproduction steps; propose evidence-linked root causes and bounded fixes.","Self-Code-Review":"Review supplied changes for correctness, security, reliability and domain conventions; report findings with evidence.","Self-Refactoring":"Identify behavior-preserving refactors inside this Engineer's domain, with test and rollback requirements.","Self-Training":"Identify skill gaps and propose focused training using trusted references and verifiable exercises.","Self-Learning":"Reuse only verified, context-relevant lessons and identify evidence-backed learning candidates.","Self-Experience-Learning":"Analyze previous outcomes and feedback to identify repeatable patterns, separating facts from assumptions.","Self-Adaptation":"Propose domain-safe adaptation to changed requirements, dependencies or runtime conditions.","Self-Optimization":"Propose measurable domain-specific performance/resource improvements with baseline and target.","Self-Correction":"Identify failures or inconsistencies and propose bounded corrective actions with regression checks.","Self-Validation":"Check capability outputs for evidence, correctness, domain boundaries and unsupported success claims.","Self-Automation":"Identify repeatable workflows suitable for safe automation, including preconditions and failure handling.","Self-Evolution":"Turn validated learning into prioritized capability-improvement proposals; never self-modify source code.","Self-Planning":"Break the assigned domain task into ordered, bounded steps with dependencies, acceptance checks and a minimal execution path.","Self-Prioritization":"Rank domain actions by impact, urgency, risk and dependency; do high-value unblocked work first.","Self-Parallelization":"Identify independent domain work that can safely run concurrently; declare shared-file conflicts and serialize dependent changes.","Self-Context-Management":"Load and retain only task-relevant domain context; summarize evidence and decisions instead of replaying full history.","Self-Tool-Selection":"Select the smallest suitable already-available tool set for the domain task; explain capability fit and fallback.","Self-Execution":"Prepare and carry out authorized domain actions through the connected IDE agent; respect workspace permissions and report actual results only.","Self-Error-Recovery":"Classify failures, preserve diagnostics, attempt bounded safe recovery and retry only when preconditions are met.","Self-Dependency-Analysis":"Map internal/external dependencies, versions, prerequisites and blockers before changes; sequence work to avoid avoidable waiting."}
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

def run_evolution(context):
    if not isinstance(context,dict): raise TypeError("context must be a dictionary")
    if context.get("domain",DOMAIN)!=DOMAIN: raise ValueError("Cross-domain Autonomous Evolution request rejected")
    if not context.get("task") and not context.get("evidence"): raise ValueError("Task or evidence is required")
    evidence=context.get("evidence",[]); task=context.get("task","")
    results=[]
    for name in CAPABILITIES:
        results.append({"capability":name,"domain":DOMAIN,"guidance":CAPABILITY_GUIDANCE[name],"domain_scope":DOMAIN_PROFILE,"task":task,"evidence_references":evidence,"proposals":[{"type":name,"action":"Assess and propose only","acceptance":"Responsible Engineer implements within authorization and supplies reproducible verification evidence."}]})
    validation={"valid":all(x.get("domain")==DOMAIN and x.get("capability") in CAPABILITIES for x in results),"evidence_present":bool(evidence),"execution_claimed":False,"errors":[]}
    saved=_memory(context)
    proposals=bool(task or evidence)
    return {"domain":DOMAIN,"status":"PROPOSALS_READY_FOR_ENGINEER_REVIEW" if validation["valid"] and proposals else "REJECTED","modules_executed":CAPABILITIES,"domain_profile":DOMAIN_PROFILE,"results":results,"validation":validation,"memory":saved,"execution_boundary":"Analysis and evidence-backed memory only; connected IDE agent performs authorized implementation and actual tests."}
