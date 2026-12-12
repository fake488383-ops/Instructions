from typing import Any,Protocol
DOMAIN_ENGINEERS=["AI-ML Engineer","Architecture Engineer","Backend Engineer","Blockchain Engineer","Cross-Platform Engineer","Database Engineer","DevOps Engineer","Digital Twin Engineer","Frontend Engineer","Geospatial Systems Engineer","Governance Engineer","Knowledge Engineer","Networking Engineer","Observability Engineer","Performance Engineer","Privacy Engineer","Quantum Computing Engineer","Release Engineer","Reliability Engineer","Robotics Engineer","Security Engineer","Sustaining Engineer","UI-UX Engineer"]
QA_ENGINEERS=["QA Automation Engineer","QA Testing Engineer"]
ENGINEER_ORDER=DOMAIN_ENGINEERS+QA_ENGINEERS
class AgentAdapter(Protocol):
    def health(self)->dict[str,Any]: ...
    def assess(self,name:str,task:dict)->dict[str,Any]: ...
    def execute_domain(self,name:str,task:dict)->dict[str,Any]: ...
    def qa_automation(self,task:dict)->dict[str,Any]: ...
    def qa_testing(self,task:dict)->dict[str,Any]: ...
    def recover(self,failure:dict)->dict[str,Any]: ...
class Coordinator:
    def __init__(self,agent): self.agent=agent
    def assess_one(self,name,task):
        r=self.agent.assess(name,task); s=str(r.get("status","")).upper()
        if s not in {"RELEVANT","WORK_REQUIRED","NO CHANGE REQUIRED","BLOCKED"}: raise ValueError(f"Invalid assessment from {name}: {s}")
        return {"engineer":name,**r,"status":s}
    def assess_all(self,task): return [self.assess_one(n,task) for n in ENGINEER_ORDER]
    def execute_one(self,name,task):
        r=self.agent.execute_domain(name,task)
        if not isinstance(r,dict): raise TypeError(f"{name} execution must return an object")
        return {"owner":name,**r}
    def execute_domains(self,task,assessments):
        out=[]
        for a in assessments:
            if a["engineer"] in QA_ENGINEERS or a["status"]=="NO CHANGE REQUIRED": continue
            if a["status"]=="BLOCKED": out.append({"owner":a["engineer"],"status":"BLOCKED","self_test_status":"NOT_RUN"}); continue
            out.append(self.execute_one(a["engineer"],task))
        return out
