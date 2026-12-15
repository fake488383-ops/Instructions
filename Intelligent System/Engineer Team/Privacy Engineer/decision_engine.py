"""Build a domain assessment request and mandatory self-test contract."""
QA_ROLES = {"QA Automation Engineer", "QA Testing Engineer"}

def build_assessment_request(task, role, domain):
    is_qa = role in QA_ROLES
    qa_kind = {
        "QA Automation Engineer": "AUTOMATED_FINAL_QA",
        "QA Testing Engineer": "MANUAL_FINAL_QA",
    }.get(role)
    instructions = [
        "Inspect relevant project files and architecture before deciding.",
        "Infer responsibilities from the Engineer title and domain; do not wait for step-by-step instructions.",
        "Independently determine relevance, analysis depth, risks, dependencies, approach, tools, implementation, and validation.",
        "Own justified work within this domain; coordinate cross-domain dependencies instead of taking over another domain.",
        "Perform and report your own required quality checks before returning.",
        "Fix failures within your authorized domain, rerun affected checks, and preserve evidence.",
        "Never report PASS without real executed checks and inspectable evidence.",
    ]
    if is_qa:
        instructions += [
            "You are a designated final QA owner. Perform independent final QA, not merely the implementation Engineer's self-test.",
            "Record the exact test suites or manual workflows actually executed, outcomes, failures, evidence, and retests.",
            "Route product defects to the owning domain Engineer and independently retest the fixes.",
        ]
    else:
        instructions += [
            "Perform basic/domain-level self-testing for every change you make before handing the work to final QA.",
            "Return a structured self_test object with outcome, checks, and evidence. Do not claim final independent QA.",
        ]
    return {
        "role": role,
        "domain": domain,
        "task": task,
        "instructions": instructions,
        "quality_stage": "FINAL_QA" if is_qa else "ENGINEER_SELF_TEST",
        "qa_kind": qa_kind,
        "decision_owner": "connected IDE AI Agent applying this Engineer's domain expertise",
    }
