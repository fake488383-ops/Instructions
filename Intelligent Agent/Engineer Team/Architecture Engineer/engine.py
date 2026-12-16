"""Architecture Engineer autonomy contract, permission gate and evidence reporting."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load(filename):
    return json.loads((ROOT / filename).read_text(encoding="utf-8"))


def _validate_configuration(config):
    if not config.get("enabled", False):
        raise RuntimeError("Architecture Engineer is disabled")
    if config.get("autonomy") != "FULL_DOMAIN_AUTONOMY":
        raise RuntimeError("Architecture Engineer autonomy is not configured")
    if not config.get("evidence_required", True):
        raise RuntimeError("Evidence requirement cannot be disabled")


def _validate_policy(permissions):
    if permissions.get("autonomy") != "FULL_DOMAIN_AUTONOMY":
        raise RuntimeError("Permission policy autonomy does not match the Engineer")
    for key in ("allow", "deny", "approval_required"):
        if not isinstance(permissions.get(key), list):
            raise RuntimeError(f"Permission policy {key} list is missing or invalid")
    if "*" in permissions["allow"]:
        raise RuntimeError("Wildcard permissions are not accepted")


def _build_autonomy_contract(permissions, capabilities, config):
    domain_policy = capabilities.get("domain_capabilities", {})
    if domain_policy.get("mode") != "SELF_DISCOVERING_AND_EXPANDING":
        raise RuntimeError("Self-discovering capability mode is not configured")
    coordination = config.get("coordination", {})
    return {
        "mode": permissions["autonomy"], "domain_scope": permissions["scope"],
        "capability_discovery": {
            "enabled": True, "mode": domain_policy["mode"],
            "instruction": domain_policy.get("instruction", ""),
            "boundaries": domain_policy.get("boundaries", ""),
            "manual_skill_list_required": False
        },
        "self_improvement": {
            "enabled": True,
            "allowed_files": permissions.get("self_improvement", {}).get("permitted_targets", []),
            "require_evidence": True, "cannot_expand_permissions": True
        },
        "lifecycle": [
            "inspect_context", "understand_task_and_domain", "discover_skills_knowledge_and_tools",
            "analyze", "decide", "plan", "execute_authorized_actions_via_connected_agent",
            "self_test", "diagnose_and_correct_authorized_domain_issues", "retest", "report_evidence"
        ],
        "operational_orchestrator": coordination.get("operational_orchestrator", "Intelligent Agent"),
        "monitoring_and_verification": coordination.get("monitoring_and_verification", "Intelligent Engine"),
        "execution_transport": "Connected IDE AI Agent invokes MCP host tools and supplies structured evidence",
        "permission_enforcement_required": True,
        "completion_rule": "PASS only when required operations and checks actually executed and inspectable evidence is supplied"
    }


def run_task(task, execution_result, approval_provider=None):
    """Validate connected-agent execution evidence and produce the Engineer report."""
    permissions, capabilities, config = (
        _load("permissions.json"), _load("capabilities.json"), _load("configuration.json")
    )
    _validate_configuration(config)
    _validate_policy(permissions)
    if not isinstance(task, dict) or not task.get("task_id") or not task.get("prompt"):
        raise ValueError("task must include task_id and prompt")
    if not isinstance(execution_result, dict):
        raise RuntimeError("No structured result from connected IDE AI Agent MCP execution; work cannot be claimed")
    try:
        from .decision_engine import build_assessment_request
        from .execution import execute
        from .reporter import build_report
    except ImportError:
        from decision_engine import build_assessment_request
        from execution import execute
        from reporter import build_report
    role, domain = permissions["role"], permissions["domain"]
    assessment = build_assessment_request(task, role, domain, capabilities, config)
    contract = _build_autonomy_contract(permissions, capabilities, config)
    payload = {
        "task": task, "engineer": role, "domain": domain, "autonomy": permissions["autonomy"],
        "autonomy_contract": contract, "assessment_request": assessment,
        "capabilities": capabilities, "permissions": permissions, "configuration": config,
        "execution_result": execution_result,
        "knowledge_directory": str(ROOT / "knowledge"), "logs_directory": str(ROOT / "logs"),
        "instruction": (ROOT / "instruction.md").read_text(encoding="utf-8")
    }
    result = execute(payload, permissions, execution_result, approval_provider)
    return build_report(task, result, permissions, assessment)
