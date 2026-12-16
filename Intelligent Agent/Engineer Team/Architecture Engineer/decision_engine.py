"""Autonomous Architecture-domain assessment and capability discovery contract."""

def build_assessment_request(task, role, domain, capabilities=None, configuration=None):
    capabilities = capabilities or {}
    domain_policy = capabilities.get("domain_capabilities", {})
    if domain_policy.get("mode") != "SELF_DISCOVERING_AND_EXPANDING":
        raise RuntimeError("Engineer capability discovery is not enabled")
    instructions = [
        "Independently inspect the authorized project workspace, architecture, conventions, dependencies and runtime.",
        "Infer Architecture-domain responsibilities, task scope, complexity, risks and dependencies without step-by-step prompting.",
        "Discover task-required Architecture skills, knowledge and existing MCP tools; do not depend on an exhaustive manual skill list.",
        "Choose and justify architecture approaches, component boundaries, interfaces, dependency direction and verification strategy.",
        "Use only actions explicitly listed in permissions.json; requested_actions must contain exact permission action identifiers.",
        "The connected IDE AI Agent invokes MCP host tools; this module does not pretend to execute host operations itself.",
        "Install or request a tool only when the task requires it, through configured tool-management capability and authorized project-local scope.",
        "Own implementation and quality within Architecture; coordinate cross-domain changes with the owning Engineer before any write.",
        "Self-test, diagnose failures, correct authorized Architecture issues and rerun affected checks.",
        "Improve domain knowledge from verified evidence without changing governance or expanding permissions.",
        "Preserve working behavior; avoid unnecessary files, dependencies and architecture complexity.",
        "Never claim actions, tests, installations, builds or launches without inspectable execution evidence.",
        f"Permanent domain ownership: {domain}.",
        "Report decisions, changed files, action categories, tools, checks, evidence, recovery attempts and unresolved issues."
    ]
    return {
        "role": role, "domain": domain, "task": task, "instructions": instructions,
        "capability_mode": domain_policy["mode"],
        "quality_stage": "ENGINEER_SELF_TEST", "qa_kind": None,
        "decision_owner": "Engineer decides within domain permissions; connected IDE AI Agent invokes MCP tools; Intelligent Agent orchestrates; Intelligent Engine monitors and verifies"
    }
