"""Blockchain Engineer runtime contract and evidence gate."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
def _load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))
def _validate(config, policy, capabilities):
    if not config.get("enabled", False) or config.get("autonomy") != "FULL_DOMAIN_AUTONOMY":
        raise RuntimeError("Engineer is disabled or autonomy is not configured")
    if not config.get("evidence_required", True):
        raise RuntimeError("Evidence requirement cannot be disabled")
    if policy.get("autonomy") != "FULL_DOMAIN_AUTONOMY" or not isinstance(policy.get("allow"), list) or not policy["allow"] or "*" in policy["allow"]:
        raise RuntimeError("Explicit non-wildcard permission allowlist is required")
    if not isinstance(policy.get("deny"), list) or not isinstance(policy.get("approval_required"), list):
        raise RuntimeError("Permission deny-list or approval policy is invalid")
    caps = capabilities.get("domain_capabilities", {})
    if not isinstance(caps, dict) or caps.get("mode") != "SELF_DISCOVERING_AND_EXPANDING":
        raise RuntimeError("Self-discovering capability mode is not configured")
def run_task(task, execution_result, approval_provider=None):
    policy, caps, config = _load("permissions.json"), _load("capabilities.json"), _load("configuration.json")
    _validate(config, policy, caps)
    if not isinstance(task, dict) or not task.get("task_id") or not task.get("prompt"):
        raise ValueError("task must include task_id and prompt")
    if not isinstance(execution_result, dict):
        raise RuntimeError("No structured connected-agent MCP execution evidence; cannot claim completion")
    try:
        from .decision_engine import build_assessment_request
        from .execution import execute
        from .reporter import build_report
    except ImportError:
        from decision_engine import build_assessment_request
        from execution import execute
        from reporter import build_report
    role, domain = policy["role"], policy["domain"]
    assessment = build_assessment_request(task, role, domain)
    contract = {
        "mode": policy["autonomy"], "domain_scope": policy["scope"],
        "capability_discovery": {"enabled": True, "mode": caps["domain_capabilities"]["mode"], "manual_skill_list_required": False},
        "self_improvement": {"enabled": True, "allowed_files": policy.get("self_improvement", {}).get("permitted_targets", []), "cannot_expand_permissions": True},
        "lifecycle": ["inspect_context","discover_required_skills_and_knowledge","analyze","decide","plan","discover_tools","execute_via_connected_agent_mcp_tools","self_test","diagnose_and_correct_authorized_domain_issues","retest","report_evidence"],
        "execution_transport": "Connected IDE AI Agent invokes MCP host tools and supplies structured execution evidence",
        "completion_rule": "PASS only with executed checks and inspectable evidence"
    }
    payload = {"task":task,"engineer":role,"domain":domain,"autonomy":policy["autonomy"],"autonomy_contract":contract,
      "assessment_request":assessment,"quality_contract":{"stage":assessment["quality_stage"],"qa_kind":assessment["qa_kind"],"required":True,"pass_requires":["self_test.outcome=PASS","self_test.checks","self_test.evidence"],"no_false_pass":True},
      "capabilities":caps,"permissions":policy,"configuration":config,"execution_result":execution_result,
      "knowledge_directory":str(ROOT/"knowledge"),"logs_directory":str(ROOT/"logs"),"instruction":(ROOT/"instruction.md").read_text(encoding="utf-8")}
    return build_report(task, execute(payload,policy,execution_result,approval_provider), policy)
