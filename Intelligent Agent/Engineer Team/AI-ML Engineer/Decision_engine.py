"""Autonomous task assessment and Engineer-specific operating contract."""
QA_ROLES = {"QA Automation Engineer", "QA Testing Engineer"}
COMMON_AUTONOMY = [
    "Inspect project files, architecture, conventions, dependencies and runtime before acting.",
    "Infer routine domain responsibilities; do not wait for step-by-step instructions.",
    "Determine scope, requirements, risks, dependencies and analysis depth independently.",
    "Choose and justify the technical approach, design, tools and verification strategy.",
    "Discover tools through the universal MCP Server; prefer existing tools and install only task-required packages into the shared Intelligent Agent Tool Manager.",
    "Invoke workspace, command, build, test, install and application-launch operations directly through MCP tools; no Agent Adapter exists.",
    "Own execution and quality inside the assigned domain; coordinate shared or cross-domain work through Intelligent Engine.",
    "Diagnose failures, repair authorized causes, rerun checks and record recovery evidence.",
    "Use verified domain knowledge to improve decisions without silently changing governance.",
    "Preserve working behavior unless a justified requirement calls for change.",
    "Never claim an action, test, installation, launch or PASS without actual execution evidence."
]


def build_assessment_request(task, role, domain):
    is_qa = role in QA_ROLES
    qa_kind = {"QA Automation Engineer": "AUTOMATED_FINAL_QA",
               "QA Testing Engineer": "MANUAL_FINAL_QA"}.get(role)
    instructions = list(COMMON_AUTONOMY) + [
        f"Your permanent domain ownership is: {domain}.",
        "Use shared Intelligent Agent/Tool Manager resources; do not create a private Engineer Tools directory.",
        "Adapt work to task complexity; avoid redundant files and unnecessary architecture.",
        "Report decisions, changed files, tools, dependencies, checks, machine-captured evidence and unresolved issues to Intelligent Engine."
    ]
    if is_qa:
        instructions += [
            "Perform independent final QA; do not substitute implementation Engineer self-tests.",
            "QA Automation must execute real test commands and report command, working directory, exit code, pass/fail counts and output.",
            "QA Testing must discover and launch the current EXE/application when present, then perform real GUI/workflow interactions and record process identity plus interaction evidence.",
            "Route defects to Intelligent Engine; do not repair product code or assign Engineers directly."
        ]
    else:
        instructions += [
            "Perform domain self-tests before final QA.",
            "Return self_test with outcome, executed checks and inspectable evidence; do not claim independent final QA.",
            "Repair only defects inside your own domain; report host/Intelligent Agent infrastructure problems to Intelligent Engine."
        ]
    return {
        "role": role, "domain": domain, "task": task, "instructions": instructions,
        "quality_stage": "FINAL_QA" if is_qa else "ENGINEER_SELF_TEST",
        "qa_kind": qa_kind,
        "decision_owner": "Engineer decides within its domain; connected IDE AI Agent invokes MCP tools; Intelligent Engine coordinates and gates"
    }
