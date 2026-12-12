from __future__ import annotations
from pathlib import Path
from uuid import uuid4
from Core.state import StateStore,now
from Coordination.coordinator import Coordinator
from Monitoring.monitor import Monitor
from Recovery.recovery import Recovery
from Verification.verifier import Verifier
from Governance.policy import Policy
from Knowledge.knowledge import Knowledge
from Improvement.improvement import Improvements
class AutonomousIntelligentEngine:
    """One Engine runtime. The connected Agent adapter performs all host-side execution."""
    def __init__(self,agent,state_path,max_recovery_attempts=2):
        if agent is None: raise ValueError("A connected AI Agent adapter is required; execution is never simulated.")
        self.agent=agent; self.store=StateStore(state_path); self.coordinator=Coordinator(agent); self.monitor=Monitor(agent); self.recovery=Recovery(agent,max_recovery_attempts); self.verifier=Verifier(); self.policy=Policy(); self.knowledge=Knowledge(self.store); self.improvements=Improvements()
    def _save(self,t,event,details=None):
        t.setdefault("events",[]).append({"time":now(),"event":event,"details":details or {}}); t["updated_at"]=now(); self.store.save(t)
    def _invoke(self,t,name,fn):
        for attempt in range(self.recovery.max_attempts+1):
            if self.monitor.health()["healthy"]:
                try: return fn()
                except Exception as exc: error=exc
            else: error=RuntimeError("Agent adapter unhealthy or disconnected")
            rec=self.recovery.attempt(error,attempt+1); t.setdefault("recoveries",[]).append(rec); self._save(t,"RECOVERY_ATTEMPT",{"operation":name,**rec})
            if rec["status"]!="PASS" or attempt>=self.recovery.max_attempts: raise RuntimeError(f"{name} blocked: {rec.get('reason',rec.get('recovery_error',str(error)))}") from error
        raise RuntimeError(name+" failed")
    def run_task(self,request,constraints=""):
        if not request.strip(): raise ValueError("Task request cannot be empty.")
        if not self.monitor.health()["healthy"]: raise RuntimeError("Agent disconnected; no work was simulated.")
        t={"task_id":"IS-"+uuid4().hex[:12].upper(),"request":request.strip(),"constraints":constraints.strip(),"status":"IN_PROGRESS","phase":"PLANNING","assessments":[],"domain_results":[],"recoveries":[],"events":[],"created_at":now(),"updated_at":now()}
        self.store.save(t)
        try:
            t["phase"]="ALL_25_ASSESSMENTS"; self._save(t,"PLAN_CREATED",{"all_25_required":True})
            t["assessments"]=self._invoke(t,"assess_all_25",lambda:self.coordinator.assess_all(t))
            self._save(t,"ALL_25_ASSESSED",{"count":len(t["assessments"])})
            if any(x["status"]=="BLOCKED" for x in t["assessments"]): raise RuntimeError("An Engineer assessment is blocked.")
            t["phase"]="DOMAIN_IMPLEMENTATION"; t["domain_results"]=self._invoke(t,"domain_work",lambda:self.coordinator.execute_domains(t,t["assessments"]))
            self._save(t,"DOMAIN_WORK_COMPLETE",{"count":len(t["domain_results"])})
            t["phase"]="QA_AUTOMATION"; t["qa_automation"]=self._invoke(t,"qa_automation",lambda:self.agent.qa_automation(t))
            t["phase"]="QA_TESTING"; t["qa_testing"]=self._invoke(t,"qa_testing",lambda:self.agent.qa_testing(t))
            t["phase"]="FINAL_VERIFICATION"; v=self.verifier.verify(t); t["verification"]=v
            status="PASS" if v["passed"] else ("BLOCKED" if v["missing_assessments"] or v["missing_domain_work"] else "FAIL")
            t["status"]=status; t["phase"]="COMPLETED" if status=="PASS" else "NEEDS_ATTENTION"
            t["final_report"]={"task_id":t["task_id"],"status":status,"verification":v,"assessment_count":len(t["assessments"]),"domain_work_count":len(t["domain_results"]),"qa_automation":t["qa_automation"],"qa_testing":t["qa_testing"],"recoveries":t["recoveries"],"generated_at":now()}
            self._save(t,"FINAL_REPORT",{"status":status}); return t
        except Exception as exc:
            t["status"]="BLOCKED"; t["phase"]="BLOCKED"; t["blocker"]={"type":type(exc).__name__,"message":str(exc),"time":now()}; self._save(t,"TASK_BLOCKED",t["blocker"]); return t
    def get_task(self,task_id): return self.store.get(task_id)
