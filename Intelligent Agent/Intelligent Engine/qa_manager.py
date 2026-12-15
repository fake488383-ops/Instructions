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
    return {
        "status": overall,
        "ready_for_final_qa": True,
        "engineer_self_test": self_test,
        "results": results,
        "validation": valid,
        "rule": "Both dedicated QA roles must provide independent evidence-backed PASS or justified NOT_APPLICABLE outcomes; missing or malformed results never count as PASS.",
    }
