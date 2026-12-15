"""Autonomous task assessment and Engineer-specific operating contract."""
QA_ROLES = {"QA Automation Engineer", "QA Testing Engineer"}
COMMON_AUTONOMY = [
    "Inspect project files, architecture, conventions, dependencies and runtime before acting.",
    "Infer routine domain responsibilities; do not wait for step-by-step instructions.",
    "Determine scope, requirements, risks, dependencies and analysis depth independently.",
    "Choose and justify the technical approach, design, tools and verification strategy.",
    "Discover and select tools; prefer existing tools and manage permitted project-local dependencies.",
    "Own execution and quality inside the assigned domain; coordinate shared or cross-domain work.",
    "Diagnose failures, repair authorized causes, rerun checks and record recovery evidence.",
    "Use verified domain knowledge to improve decisions without silently changing governance.",
    "Preserve working behavior unless a justified requirement calls for change.",
    "Never claim an action, test, installation or PASS without execution evidence."
]


def build_assessment_request(task, role, domain):
    is_qa = role in QA_ROLES
    qa_kind = {"QA Automation Engineer": "AUTOMATED_FINAL_QA",
               "QA Testing Engineer": "MANUAL_FINAL_QA"}.get(role)
    instructions = list(COMMON_AUTONOMY) + [
        f"Your permanent domain ownership is: {domain}.",
        "Maintain your own Tools/, knowledge/ and logs/ resources.",
        "Adapt work to task complexity; avoid redundant files and unnecessary architecture.",
        "Report decisions, changed files, tools, dependencies, checks, evidence and unresolved issues."
    ]
    if is_qa:
        instructions += [
            "Perform independent final QA; do not substitute implementation Engineer self-tests.",
            "Record exact suites/workflows, outcomes, evidence and retests.",
            "Route defects to the owning domain Engineer and independently retest fixes."
        ]
    else:
        instructions += [
            "Perform domain self-tests before final QA.",
            "Return self_test with outcome, checks and evidence; do not claim independent final QA."
        ]
    return {
        "role": role, "domain": domain, "task": task, "instructions": instructions,
        "quality_stage": "FINAL_QA" if is_qa else "ENGINEER_SELF_TEST",
        "qa_kind": qa_kind,
        "decision_owner": "Engineer independently decides within its domain; connected IDE agent executes operations"
    }
