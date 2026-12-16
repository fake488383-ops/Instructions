"""Geospatial Systems Engineer runtime contract and evidence gate."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def _load(n): return json.loads((ROOT/n).read_text(encoding="utf-8"))
def _validate(c,p,k):
 if not c.get("enabled",False) or c.get("autonomy")!="FULL_DOMAIN_AUTONOMY" or not c.get("evidence_required",True): raise RuntimeError("Engineer configuration or evidence gate is invalid")
 if p.get("autonomy")!="FULL_DOMAIN_AUTONOMY" or not isinstance(p.get("allow"),list) or not p["allow"] or "*" in p["allow"]: raise RuntimeError("Explicit non-wildcard permission allowlist is required")
 if not isinstance(p.get("deny"),list) or not isinstance(p.get("approval_required"),list): raise RuntimeError("Permission policy is invalid")
 d=k.get("domain_capabilities",{})
 if not isinstance(d,dict) or d.get("mode")!="SELF_DISCOVERING_AND_EXPANDING": raise RuntimeError("Self-discovering capability mode is not configured")
def run_task(task,execution_result,approval_provider=None):
 p,k,c=_load("permissions.json"),_load("capabilities.json"),_load("configuration.json"); _validate(c,p,k)
 if not isinstance(task,dict) or not task.get("task_id") or not task.get("prompt"): raise ValueError("task must include task_id and prompt")
 if not isinstance(execution_result,dict): raise RuntimeError("No structured connected-agent MCP evidence; cannot claim completion")
 try:
  from .decision_engine import build_assessment_request
  from .execution import execute
  from .reporter import build_report
 except ImportError:
  from decision_engine import build_assessment_request
  from execution import execute
  from reporter import build_report
 role,domain=p["role"],p["domain"]; assessment=build_assessment_request(task,role,domain)
 contract={"mode":p["autonomy"],"domain_scope":p["scope"],"capability_discovery":{"enabled":True,"mode":k["domain_capabilities"]["mode"],"manual_skill_list_required":False},"self_improvement":{"enabled":True,"allowed_files":p.get("self_improvement",{}).get("permitted_targets",[]),"cannot_expand_permissions":True},"lifecycle":["inspect_context","discover_required_skills_and_knowledge","analyze","decide","plan","discover_tools","execute_via_connected_agent_mcp_tools","self_test","diagnose_and_correct_authorized_domain_issues","retest","report_evidence"],"execution_transport":"Connected IDE AI Agent invokes MCP host tools and supplies structured execution evidence","completion_rule":"PASS only with executed checks and inspectable evidence"}
 payload={"task":task,"engineer":role,"domain":domain,"autonomy":p["autonomy"],"autonomy_contract":contract,"assessment_request":assessment,"quality_contract":{"stage":assessment["quality_stage"],"qa_kind":assessment["qa_kind"],"required":True,"pass_requires":["self_test.outcome=PASS","self_test.checks","self_test.evidence"],"no_false_pass":True},"capabilities":k,"permissions":p,"configuration":c,"execution_result":execution_result,"knowledge_directory":str(ROOT/"knowledge"),"logs_directory":str(ROOT/"logs"),"instruction":(ROOT/"instruction.md").read_text(encoding="utf-8")}
 return build_report(task,execute(payload,p,execution_result,approval_provider),p)
