from Core.state import now
class Monitor:
    def __init__(self,agent): self.agent=agent
    def health(self):
        try:
            r=self.agent.health()
            return {"healthy":isinstance(r,dict) and r.get("healthy") is True,"checked_at":now(),"detail":r}
        except Exception as e: return {"healthy":False,"checked_at":now(),"detail":f"{type(e).__name__}: {e}"}
    def progress(self,t):
        return {"assessments":len(t.get("assessments",[])),"expected":25,"domain_results":len(t.get("domain_results",[])),"qa_automation":bool(t.get("qa_automation")),"qa_testing":bool(t.get("qa_testing")),"phase":t.get("phase")}
