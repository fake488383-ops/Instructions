from Coordination.coordinator import ENGINEER_ORDER,DOMAIN_ENGINEERS
class Verifier:
    def verify(self,t):
        a={x.get("engineer"):x for x in t.get("assessments",[])}; w={x.get("owner"):x for x in t.get("domain_results",[])}
        all25 = (
            len(t.get("assessments", [])) == 25
            and set(a) == set(ENGINEER_ORDER)
            and all(
                a[name].get("status") in {"RELEVANT", "WORK_REQUIRED", "NO CHANGE REQUIRED"}
                and isinstance(a[name].get("evidence"), str)
                and bool(a[name]["evidence"].strip())
                for name in ENGINEER_ORDER
            )
        )
        domains=[]
        for n in DOMAIN_ENGINEERS:
            if a.get(n,{}).get("status")=="NO CHANGE REQUIRED": domains.append(True)
            else:
                r=w.get(n,{}); domains.append(r.get("status")=="PASS" and r.get("self_test_status")=="PASS" and bool(r.get("self_test_evidence") or r.get("evidence")))
        q1=t.get("qa_automation") or {}; q2=t.get("qa_testing") or {}
        gates={"all_25_assessed":all25,"all_domain_work_and_self_tests_pass":len(domains)==23 and all(domains),"qa_automation_pass_with_evidence":q1.get("status")=="PASS" and bool(q1.get("evidence")),"qa_testing_pass_with_evidence":q2.get("status")=="PASS" and bool(q2.get("evidence")),"no_unresolved_corrections":not t.get("unresolved_corrections",[])}
        return {"passed":all(gates.values()),"gates":gates,"missing_assessments":[n for n in ENGINEER_ORDER if n not in a or a[n].get("status") not in {"RELEVANT", "WORK_REQUIRED", "NO CHANGE REQUIRED"} or not isinstance(a[n].get("evidence"), str) or not a[n]["evidence"].strip()],"missing_domain_work":[n for n in DOMAIN_ENGINEERS if a.get(n,{}).get("status") in {"RELEVANT","WORK_REQUIRED"} and n not in w]}
