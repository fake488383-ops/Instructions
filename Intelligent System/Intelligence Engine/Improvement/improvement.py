from uuid import uuid4
from Core.state import now
class Improvements:
    REQUIRED=("problem","evidence","proposed_change","test_plan","rollback_plan")
    def propose(self,data):
        missing=[k for k in self.REQUIRED if not str(data.get(k,"")).strip()]
        if missing: raise ValueError("Missing: "+", ".join(missing))
        return {"id":"IMPROVE-"+uuid4().hex[:10].upper(),"created_at":now(),"status":"PROPOSED_REQUIRES_TEST_AND_APPROVAL",**{k:str(data[k]).strip() for k in self.REQUIRED}}
    def validate(self,p,tests_passed,approval=""):
        if not tests_passed: return {**p,"status":"REJECTED_TEST_FAILURE"}
        if not approval.strip(): return {**p,"status":"AWAITING_EXPLICIT_APPROVAL"}
        return {**p,"status":"VALIDATED_APPROVED_NOT_AUTO_APPLIED","approval":approval}
