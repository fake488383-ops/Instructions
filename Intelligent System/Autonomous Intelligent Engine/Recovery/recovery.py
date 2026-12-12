from Core.state import now
class Recovery:
    def __init__(self,agent,max_attempts=2): self.agent=agent; self.max_attempts=max(0,min(int(max_attempts),5))
    def attempt(self,error,number):
        x={"attempt":number,"time":now(),"failure":f"{type(error).__name__}: {error}","status":"BLOCKED"}
        if number>self.max_attempts: x["reason"]="Recovery limit reached"; return x
        try:
            r=self.agent.recover({"failure":x["failure"],"attempt":number}); x["adapter_result"]=r
            x["status"]="PASS" if isinstance(r,dict) and r.get("recovered") is True and self.agent.health().get("healthy") is True else "BLOCKED"
            if x["status"]!="PASS": x["reason"]="Fresh health check did not confirm recovery"
        except Exception as e: x.update(status="FAIL",recovery_error=f"{type(e).__name__}: {e}")
        return x
