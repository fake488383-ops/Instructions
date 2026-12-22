"""Gate capability registration on validation and independent QA."""
CAPABILITY="Capability_Integration"
DOMAIN="Intelligent Brain"
QA={"QA Automation Engineer","QA Testing Engineer"}
def integration_gate(validation,qa_results,manifest):
    required={"name","module","version","entrypoint","test_command","source_hash"}
    if not isinstance(validation,dict) or validation.get("status")!="PASS": return {"status":"REJECTED","reason":"Validation did not PASS."}
    if not isinstance(qa_results,dict) or set(qa_results)!=QA or any(x!="PASS" for x in qa_results.values()): return {"status":"REJECTED","reason":"Both independent QA Engineers must PASS."}
    if not isinstance(manifest,dict) or not required.issubset(manifest): return {"status":"REJECTED","reason":"Capability manifest incomplete."}
    return {"capability":CAPABILITY,"domain":DOMAIN,"status":"INTEGRATION_ALLOWED","manifest":manifest,"activation_claimed":False}
