"""Build an evidence-based report and preserve the distinction between self-test and final QA."""
try:
    from .verification import verify_result
except ImportError:
    from verification import verify_result


def build_report(task, result, policy):
    role = policy["role"]
    verification = verify_result(result, role)
    report = {
        "task_id": task["task_id"],
        "engineer": role,
        "domain": policy["domain"],
        "status": result["status"],
        "summary": result["summary"],
        "rationale": result.get("rationale", ""),
        "decisions": result.get("decisions", []),
        "changed_files": result.get("changed_files", []),
        "tools_used": result.get("tools_used", []),
        "checks_executed": result.get("checks_executed", []),
        "evidence": result.get("evidence", []),
        "dependencies": result.get("dependencies", []),
        "unresolved_issues": result.get("unresolved_issues", []),
        "limitations": result.get("limitations", []),
        "verification": verification,
    }
    if role in {"QA Automation Engineer", "QA Testing Engineer"}:
        report["final_qa"] = result.get("final_qa", {})
    else:
        report["self_test"] = result.get("self_test", {})
    return report
