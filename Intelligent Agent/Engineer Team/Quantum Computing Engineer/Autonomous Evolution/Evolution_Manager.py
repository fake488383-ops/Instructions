"""Autonomous Evolution for Quantum Computing Engineer; domain-specific and evidence-gated."""
from pathlib import Path
import json,sqlite3
DOMAIN="Quantum Computing"
CAPABILITIES=["Self-Testing","Self-Debugging","Self-Code-Review","Self-Refactoring","Self-Training","Self-Learning","Self-Experience-Learning","Self-Adaptation","Self-Optimization","Self-Correction","Self-Validation","Self-Automation","Self-Evolution"]
DOMAIN_PROFILE=["circuit and algorithm testing","simulation and result validation","quantum workflow debugging","circuit review and refactoring","resource and fidelity optimization"]
GUIDANCE={"Self-Testing":"Create domain-specific unit, integration, regression and acceptance test plans; never claim execution without test-run evidence.","Self-Debugging":"Analyze supplied errors, logs and reproduction steps; propose evidence-linked root causes and bounded fixes.","Self-Code-Review":"Review supplied changes for correctness, security, reliability and domain conventions; report findings with evidence.","Self-Refactoring":"Identify behavior-preserving refactors inside this Engineer's domain, with test and rollback requirements.","Self-Training":"Identify skill gaps and propose focused training using trusted references and verifiable exercises.","Self-Learning":"Reuse only verified, context-relevant lessons and identify evidence-backed learning candidates.","Self-Experience-Learning":"Analyze previous outcomes and feedback to identify repeatable patterns, separating facts from assumptions.","Self-Adaptation":"Propose domain-safe adaptation to changed requirements, dependencies or runtime conditions.","Self-Optimization":"Propose measurable domain-specific performance/resource improvements with baseline and target.","Self-Correction":"Identify failures or inconsistencies and propose bounded corrective actions with regression checks.","Self-Validation":"Check capability outputs for evidence, correctness, domain boundaries and unsupported success claims.","Self-Automation":"Identify repeatable workflows suitable for safe automation, including preconditions and failure handling.","Self-Evolution":"Turn validated learning into prioritized capability-improvement proposals; never self-modify source code."}
DB=Path(__file__).resolve().parent/"evolution_memory.sqlite3"
def _memory(c):
 x=c.get("completed_outcome")
 if not isinstance(x,dict): return {"saved":False,"reason":"No completed outcome supplied"}
 task=x.get("task",c.get("task")); outcome=x.get("outcome"); status=x.get("status"); evidence=x.get("evidence",[])
 if not isinstance(task,str) or not task.strip() or not isinstance(outcome,str) or not outcome.strip(): raise ValueError("Completed outcome requires task and outcome")
 if status not in {"PASS","FAIL","PARTIAL","NO_CHANGE","BLOCKED"}: raise ValueError("Invalid completion status")
 if status=="PASS" and not evidence: raise ValueError("PASS requires evidence")
 path=Path(c.get("memory_path",DB)); path.parent.mkdir(parents=True,exist_ok=True)
 with sqlite3.connect(str(path)) as db:
  db.execute("CREATE TABLE IF NOT EXISTS experiences(id INTEGER PRIMARY KEY,task TEXT,outcome TEXT,status TEXT,evidence TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
  db.execute("CREATE TABLE IF NOT EXISTS lessons(id INTEGER PRIMARY KEY,lesson TEXT,evidence TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
  db.execute("CREATE TABLE IF NOT EXISTS performance(id INTEGER PRIMARY KEY,task TEXT,metrics TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
  cur=db.execute("INSERT INTO experiences(task,outcome,status,evidence) VALUES(?,?,?,?)",(task,outcome,status,json.dumps(evidence))); saved=0
  for v in c.get("validated_lessons",[]):
   if isinstance(v,dict) and v.get("verified") is True and v.get("evidence"): db.execute("INSERT INTO lessons(lesson,evidence) VALUES(?,?)",(v.get("lesson",""),json.dumps(v["evidence"]))); saved+=1
  if isinstance(c.get("performance_metrics"),dict) and c["performance_metrics"]: db.execute("INSERT INTO performance(task,metrics) VALUES(?,?)",(task,json.dumps(c["performance_metrics"])))
  return {"saved":True,"experience_id":cur.lastrowid,"verified_lessons_saved":saved}
def run_evolution(context):
 if not isinstance(context,dict): raise TypeError("context must be a dictionary")
 if context.get("domain",DOMAIN)!=DOMAIN: raise ValueError("Cross-domain request rejected")
 if not context.get("task") and not context.get("evidence"): raise ValueError("Task or evidence required")
 out=[{"capability":n,"domain":DOMAIN,"guidance":GUIDANCE[n],"domain_scope":DOMAIN_PROFILE,"proposals":[{"type":n,"action":"Assess and propose only","acceptance":"Engineer implements within authorization and supplies reproducible evidence."}],"evidence_references":context.get("evidence",[])} for n in CAPABILITIES]
 valid=all(x["domain"]==DOMAIN and x["capability"] in CAPABILITIES for x in out)
 return {"domain":DOMAIN,"status":"PROPOSALS_READY_FOR_ENGINEER_REVIEW" if valid else "REJECTED","modules_executed":CAPABILITIES,"domain_profile":DOMAIN_PROFILE,"results":out,"validation":{"valid":valid,"evidence_present":bool(context.get("evidence")),"execution_claimed":False},"memory":_memory(context),"execution_boundary":"Analysis and evidence-backed memory only; connected IDE agent performs authorized implementation and actual tests."}
