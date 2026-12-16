"""Architecture Engineer runtime contract and evidence gate.

The connected IDE AI Agent performs actual work through MCP host tools.
This module validates the supplied execution evidence and applies the
Engineer's autonomy, capability-discovery, and permission contracts.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load(filename):
    path = ROOT / filename
    return json.loads(path.read_text(encoding="utf-8"))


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
    if not isinstance(permissions.get("allow"), list) or "*" in permissions["allow"]:
        raise RuntimeError("Explicit action allowlist is required; wildcard permissions are not accepted")
    if not isinstance(permissions.get("deny"), list):
        raise RuntimeError("Permission deny-list is missing or invalid")
    if not isinstance(permissions.get("approval_required"), list):
        raise RuntimeError("Approval policy is missing or invalid")


def _build_autonomy_contract(permissions, capabilities):
    capability_policy = capabilities.get("domain_capabilities", {})
    if capability_policy.get("mode") != "SELF_DISCOVERING_AND_EXPANDING":
        raise RuntimeError("Self-discovering capability mode is not configured")

    return {
        "mode": permissions["autonomy"],
        "domain_scope": permissions["scope"],
        "capability_discovery": {
            "enabled": True,
            "mode": capability_policy["mode"],
            "behavior": "Infer task-required Architecture skills from task context and project evidence; discover suitable knowledge and tools; report gaps when unavailable.",
            "manual_skill_list_required": False
        },
        "self_improvement": {
            "enabled": True,
            "allowed_files": permissions.get("self_improvement", {}).get("permitted_targets", []),
            "require_evidence": True,
            "cannot_expand_permissions": True
        },
        "lifecycle": [
            "inspect_context",
            "discover_required_skills_and_knowledge",
            "analyze",
            "decide",
            "plan",
            "discover_tools",
            "execute_via_connected_agent_mcp_tools",
            "self_test",
            "diagnose_and_correct_authorized_domain_issues",
            "retest",
            "report_evidence"
        ],
        "execution_transport": "Connected IDE AI Agent invokes MCP host tools and supplies structured execution evidence",
        "agent_adapter_required": False,
        "completion_rule": "PASS only when required operations and checks actually executed and inspectable evidence is supplied"
    }


def run_task(task, execution_result, approval_provider=None):
    """Validate actual MCP-host execution evidence for an Architecture task."""
    permissions = _load("permissions.json")
    capabilities = _load("capabilities.json")
    config = _load("configuration.json")
    _validate_configuration(config)
    _validate_policy(permissions)

    if not isinstance(task, dict) or not task.get("task_id") or not task.get("prompt"):
        raise ValueError("task must include task_id and prompt")
    if not isinstance(execution_result, dict):
        raise RuntimeError(
            "No structured result from connected IDE AI Agent MCP execution; "
            "the Engineer cannot claim that work was performed"
        )

    try:
        from .decision_engine import build_assessment_request
        from .execution import execute
        from .reporter import build_report
    except ImportError:
        from decision_engine import build_assessment_request
        from execution import execute
        from reporter import build_report

    role = permissions["role"]
    domain = permissions["domain"]
    assessment = build_assessment_request(task, role, domain)
    autonomy_contract = _build_autonomy_contract(permissions, capabilities)

    quality_contract = {
        "stage": assessment["quality_stage"],
        "qa_kind": assessment["qa_kind"],
        "required": True,
        "pass_requires": (
            ["final_qa.outcome=PASS", "final_qa.checks", "final_qa.evidence"]
            if assessment["quality_stage"] == "FINAL_QA"
            else ["self_test.outcome=PASS", "self_test.checks", "self_test.evidence"]
        ),
        "no_false_pass": True
    }

    payload = {
        "task": task,
        "engineer": role,
        "domain": domain,
        "autonomy": permissions["autonomy"],
        "autonomy_contract": autonomy_contract,
        "assessment_request": assessment,
        "quality_contract": quality_contract,
        "capabilities": capabilities,
        "permissions": permissions,
        "configuration": config,
        "execution_result": execution_result,
        "tools_directory": str(ROOT.parent.parent / "Tool Manager"),
        "knowledge_directory": str(ROOT / "knowledge"),
        "logs_directory": str(ROOT / "logs"),
        "instruction": (ROOT / "instruction.md").read_text(encoding="utf-8")
    }

    result = execute(payload, permissions, execution_result, approval_provider)
    return build_report(task, result, permissions)
