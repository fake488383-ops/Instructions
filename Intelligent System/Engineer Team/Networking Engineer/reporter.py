"""Build an evidence-based report for the central coordinator."""
try:
    from .verification import verify_result
except ImportError:
    from verification import verify_result
def build_report(task, result, policy):
    verification = verify_result(result)
    return {
        "task_id": task["task_id"], "engineer": policy["role"], "domain": policy["domain"],
        "status": result["status"], "summary": result["summary"],
        "rationale": result.get("rationale", ""), "decisions": result.get("decisions", []),
        "changed_files": result.get("changed_files", []), "tools_used": result.get("tools_used", []),
        "checks_executed": result.get("checks_executed", []), "evidence": result.get("evidence", []),
        "dependencies": result.get("dependencies", []), "unresolved_issues": result.get("unresolved_issues", []),
        "limitations": result.get("limitations", []), "verification": verification
    }
