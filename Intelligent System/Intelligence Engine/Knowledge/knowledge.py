from uuid import uuid4
from Core.state import now
class Knowledge:
    def __init__(self,store): self.store=store
    def record(self,summary,evidence,validation):
        if not all(str(x).strip() for x in (summary,evidence,validation)): raise ValueError("Summary, evidence and validation required.")
        x={"id":"LESSON-"+uuid4().hex[:10].upper(),"summary":summary.strip(),"evidence":evidence.strip(),"validation":validation.strip(),"created_at":now(),"status":"VALIDATED"}
        self.store.add_lesson(x); return x
