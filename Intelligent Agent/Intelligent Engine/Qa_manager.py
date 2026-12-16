"""Validate selected Engineer self-tests and the two independent final-QA outcomes."""

QA_ROLES = ("QA Automation Engineer", "QA Testing Engineer")


def engineer_self_test_gate(engineer_results):
    """Gate final QA on only the domain Engineers selected for this task."""
    if not isinstance(engineer_results, list) or not engineer_results:
        return {
            "status": "BLOCKED",
            "ready_for_final_qa": False,
            "results": [],
            "reason": "No selected domain Engineer self-test results were supplied.",
        }

    failures = []
    normalized = []
    seen = set()
    for item in engineer_results:
        if not isinstance(item, dict) or not item.get("engineer"):
            failures.append("Malformed Engineer result")
            continue
        role = item["engineer"]
        if role in seen:
            failures.append(f"{role}: duplicate Engineer result")
            continue
        seen.add(role)
        status = str(item.get("status", "NOT_REPORTED")).upper()
        self_test = item.get("self_test")
        if status == "PASS":
            valid = (
                isinstance(self_test, dict)
                and str(self_test.get("outcome", "")).upper() == "PASS"
                and isinstance(self_test.get("checks"), list)
                and bool(self_test["checks"])
                and isinstance(self_test.get("evidence"), list)
                and bool(self_test["evidence"])
            )
            if not valid:
                failures.append(f"{role}: PASS missing valid self_test checks/evidence")
        elif status == "NO_CHANGE" and isinstance(item.get("rationale"), str) and item["rationale"].strip():
            pass
        else:
            failures.append(f"{role}: self-test status is {status}")

        normalized.append({"engineer": role, "status": status, "self_test": self_test or {}})

    return {
        "status": "PASS" if not failures else "BLOCKED",
        "ready_for_final_qa": not failures,
        "results": normalized,
        "failures": failures,
        "reason": "All selected Engineers passed self-verification or recorded justified NO_CHANGE."
        if not failures else "Final QA must not start until every selected Engineer self-test is resolved.",
    }


def _validate_final_qa(result, role):
    if not isinstance(result, dict):
        return False
    qa = result.get("final_qa")
    expected_kind = (
        "AUTOMATED_FINAL_QA" if role == "QA Automation Engineer" else "MANUAL_FINAL_QA"
    )
    if not isinstance(qa, dict) or qa.get("kind") != expected_kind:
        return False

    result_status = str(result.get("status", "")).upper()
    outcome = str(qa.get("outcome", "")).upper()
    evidence = qa.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        return False

    if result_status == "NOT_APPLICABLE" and outcome == "NOT_APPLICABLE":
        reason = qa.get("reason") or result.get("reason")
        return isinstance(reason, str) and bool(reason.strip())

    return (
        result_status == "PASS"
        and outcome == "PASS"
        and isinstance(qa.get("checks"), list)
        and bool(qa["checks"])
    )


DOMAIN_ENGINEERS = (
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
)


def build_repair_plan(qa_results):
    """Convert QA findings into Engine-owned assignments; never dispatch directly to Engineers."""
    assignments = {}
    unresolved = []
    qa_failures_without_findings = []

    for qa_role in QA_ROLES:
        result = qa_results.get(qa_role) if isinstance(qa_results, dict) else None
        result_status = str(result.get("status", "NOT_REPORTED")).upper() if isinstance(result, dict) else "NOT_REPORTED"
        final_qa = result.get("final_qa", {}) if isinstance(result, dict) else {}
        findings = final_qa.get("findings", []) if isinstance(final_qa, dict) else []
        if result_status == "FAIL" and not findings:
            qa_failures_without_findings.append(qa_role)
        elif result_status not in {"PASS", "NOT_APPLICABLE", "FAIL"}:
            unresolved.append({"qa_role": qa_role, "reason": f"QA outcome is {result_status}; resolve the QA blocker before repair planning."})
        if findings and result_status != "FAIL":
            unresolved.append({"qa_role": qa_role, "reason": "Structured defects were supplied without a FAIL QA outcome."})
            continue
        for index, finding in enumerate(findings):
            if not isinstance(finding, dict):
                unresolved.append({"qa_role": qa_role, "finding": index, "reason": "Malformed finding"})
                continue
            owner = finding.get("responsible_engineer") or finding.get("owner")
            evidence = finding.get("evidence")
            summary = finding.get("summary") or finding.get("description")
            if owner not in DOMAIN_ENGINEERS or not summary or not evidence:
                unresolved.append({
                    "qa_role": qa_role,
                    "finding_id": finding.get("id", index),
                    "reason": "Finding requires a valid Domain Engineer owner, summary, and evidence.",
                })
                continue
            assignments.setdefault(owner, []).append({
                "id": finding.get("id", f"{qa_role}-{index + 1}"),
                "reported_by": qa_role,
                "summary": summary,
                "evidence": evidence,
            })

    if unresolved or qa_failures_without_findings:
        status = "BLOCKED"
    elif assignments:
        status = "REPAIR_REQUIRED"
    else:
        status = "NO_REPAIR_REQUIRED"

    return {
        "status": status,
        "assignments": assignments,
        "unresolved_findings": unresolved,
        "qa_failures_without_structured_findings": qa_failures_without_findings,
        "decision_owner": "Intelligent Engine",
        "qa_retest_roles_after_repairs": list(QA_ROLES) if assignments and not unresolved else [],
        "rule": "QA Engineers report only to Intelligent Engine. Intelligent Engine validates ownership and assigns development fixes to Domain Engineers.",
    }


def build_retest_plan(repair_results, required_engineers=None):
    """Require every assigned Domain Engineer fix before reactivating both QA roles."""
    if not isinstance(repair_results, list) or not repair_results:
        return {"status": "BLOCKED", "reason": "No Domain Engineer repair results were supplied.", "qa_roles": []}

    unresolved = []
    completed_engineers = set()
    for item in repair_results:
        if not isinstance(item, dict) or item.get("engineer") not in DOMAIN_ENGINEERS:
            unresolved.append("Malformed repair result or unknown Domain Engineer.")
            continue
        engineer = item["engineer"]
        if str(item.get("status", "")).upper() != "PASS" or not str(item.get("evidence", "")).strip():
            unresolved.append(f"{engineer}: fix is not evidence-backed PASS.")
        else:
            completed_engineers.add(engineer)
    missing_engineers = set(required_engineers or []) - completed_engineers
    unresolved.extend(f"{engineer}: assigned repair result is missing." for engineer in sorted(missing_engineers))

    return {
        "status": "READY_FOR_QA_RETEST" if not unresolved else "REPAIR_STILL_REQUIRED",
        "qa_roles": list(QA_ROLES) if not unresolved else [],
        "unresolved_repairs": unresolved,
        "decision_owner": "Intelligent Engine",
        "rule": "After all assigned Engineers pass their own fix checks, reactivate QA Automation Engineer and QA Testing Engineer for independent retesting.",
    }


def qa_gate(engineer_results, automation_result, manual_result):
    self_test = engineer_self_test_gate(engineer_results)
    if not self_test["ready_for_final_qa"]:
        return {
            "status": self_test["status"],
            "ready_for_final_qa": False,
            "engineer_self_test": self_test,
            "results": {
                "QA Automation Engineer": automation_result,
                "QA Testing Engineer": manual_result,
            },
            "rule": "Final QA is gated until every selected domain Engineer provides passing self-tests or justified NO_CHANGE.",
        }

    results = {
        "QA Automation Engineer": automation_result,
        "QA Testing Engineer": manual_result,
    }
    valid = {
        "QA Automation Engineer": _validate_final_qa(automation_result, "QA Automation Engineer"),
        "QA Testing Engineer": _validate_final_qa(manual_result, "QA Testing Engineer"),
    }
    statuses = [
        str(item.get("status", "NOT_REPORTED")).upper()
        if isinstance(item, dict) else "NOT_REPORTED"
        for item in results.values()
    ]
    if all(valid.values()):
        overall = "PASS"
    elif any(status == "FAIL" for status in statuses):
        overall = "FAIL"
    else:
        overall = "BLOCKED"
    repair_plan = build_repair_plan(results) if overall == "FAIL" else None
    return {
        "status": overall,
        "ready_for_final_qa": True,
        "engineer_self_test": self_test,
        "results": results,
        "validation": valid,
        "repair_plan": repair_plan,
        "rule": "Both dedicated QA roles must provide independent evidence-backed PASS or justified NOT_APPLICABLE outcomes. QA failures are routed to Intelligent Engine for Domain Engineer assignment and QA retesting.",
    }
