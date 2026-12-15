"""Enforce Engineer self-test gates before the two designated final-QA stages."""

QA_ROLES = ("QA Automation Engineer", "QA Testing Engineer")


def engineer_self_test_gate(engineer_results):
    if not isinstance(engineer_results, list) or not engineer_results:
        return {
            "status": "BLOCKED",
            "ready_for_final_qa": False,
            "results": [],
            "reason": "No domain Engineer self-test results were supplied.",
        }

    failures = []
    normalized = []
    for item in engineer_results:
        if not isinstance(item, dict) or not item.get("engineer"):
            failures.append("Malformed Engineer result")
            continue
        role = item["engineer"]
        status = str(item.get("status", "NOT_REPORTED")).upper()
        self_test = item.get("self_test")
        if status == "PASS":
            valid = (
                isinstance(self_test, dict)
                and self_test.get("outcome") == "PASS"
                and isinstance(self_test.get("checks"), list)
                and bool(self_test["checks"])
                and isinstance(self_test.get("evidence"), list)
                and bool(self_test["evidence"])
            )
            if not valid:
                failures.append(f"{role}: PASS missing valid self_test checks/evidence")
        elif status == "NO_CHANGE" and item.get("rationale"):
            pass
        else:
            failures.append(f"{role}: self-test status is {status}")

        normalized.append({"engineer": role, "status": status, "self_test": self_test or {}})

    return {
        "status": "PASS" if not failures else "BLOCKED",
        "ready_for_final_qa": not failures,
        "results": normalized,
        "failures": failures,
        "reason": "All assigned Engineers passed self-verification or recorded justified NO_CHANGE."
        if not failures else "Final QA must not start until every assigned Engineer self-test is resolved.",
    }


def _validate_final_qa(result, role):
    if not isinstance(result, dict):
        return False
    qa = result.get("final_qa")
    expected_kind = (
        "AUTOMATED_FINAL_QA" if role == "QA Automation Engineer" else "MANUAL_FINAL_QA"
    )
    return (
        str(result.get("status", "")).upper() == "PASS"
        and isinstance(qa, dict)
        and qa.get("kind") == expected_kind
        and qa.get("outcome") == "PASS"
        and isinstance(qa.get("checks"), list)
        and bool(qa["checks"])
        and isinstance(qa.get("evidence"), list)
        and bool(qa["evidence"])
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
            "rule": "Final QA is gated until all assigned domain Engineers provide passing self-tests or justified NO_CHANGE.",
        }

    results = {
        "QA Automation Engineer": automation_result,
        "QA Testing Engineer": manual_result,
    }
    valid = {
        "QA Automation Engineer": _validate_final_qa(automation_result, "QA Automation Engineer"),
        "QA Testing Engineer": _validate_final_qa(manual_result, "QA Testing Engineer"),
    }
    statuses = [str(item.get("status", "NOT_REPORTED")).upper()
                if isinstance(item, dict) else "NOT_REPORTED"
                for item in results.values()]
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
        "rule": "Both dedicated QA roles must provide independent final-QA evidence; missing or malformed results never count as PASS.",
    }
