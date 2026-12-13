"""Evidence-only final verification for the direct MCP workflow."""
from Coordination.coordinator import DOMAIN_ENGINEERS, QA_ENGINEERS


class Verifier:
    def verify(self, task: dict) -> dict:
        assessments = {row.get("engineer"): row for row in task.get("assessments", [])}
        packages = task.get("work_packages", [])
        qa = {row.get("engineer"): row for row in task.get("qa_results", [])}
        all_assessed = (
            len(task.get("assessments", [])) == len(DOMAIN_ENGINEERS)
            and set(assessments) == set(DOMAIN_ENGINEERS)
            and all(
                row.get("status") in {"WORK REQUIRED", "NO CHANGE REQUIRED", "BLOCKED"}
                and isinstance(row.get("evidence"), str) and bool(row["evidence"].strip())
                for row in assessments.values()
            )
        )
        domain_work_pass = all(
            package.get("status") == "DONE"
            and isinstance(package.get("result"), dict)
            and str(package["result"].get("self_test_status", "")).upper() == "PASS"
            and bool(package["result"].get("self_test_evidence"))
            for package in packages
        )
        qa_pass = all(
            name in qa and qa[name].get("status") == "PASS"
            and isinstance(qa[name].get("evidence"), str) and bool(qa[name]["evidence"].strip())
            for name in QA_ENGINEERS
        )
        gates = {
            "all_23_domain_engineers_assessed": all_assessed,
            "all_required_domain_work_and_self_tests_pass": domain_work_pass,
            "qa_automation_then_manual_pass": qa_pass,
            "no_blocked_assessment_or_package": not any(
                row.get("status") == "BLOCKED" for row in assessments.values()
            ) and not any(package.get("status") == "BLOCKED" for package in packages),
        }
        return {
            "passed": all(gates.values()),
            "gates": gates,
            "missing_assessments": [name for name in DOMAIN_ENGINEERS if name not in assessments],
            "incomplete_packages": [p.get("package_id") for p in packages if p.get("status") != "DONE"],
            "missing_qa": [name for name in QA_ENGINEERS if name not in qa or qa[name].get("status") != "PASS"],
        }
