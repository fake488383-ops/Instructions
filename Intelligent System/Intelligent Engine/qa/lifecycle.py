from ..models import QA_ROLES


def _require_evidence_list(value, label):
    if not isinstance(value, list) or not value:
        raise ValueError(label + " must be a non-empty evidence list.")
    return value


def _validate_qa_pass(role, item):
    _require_evidence_list(item.get("evidence"), role + " evidence")
    checks = _require_evidence_list(item.get("checks_executed"), role + " checks_executed")

    if role == "QA Automation Engineer":
        passed = 0
        for check in checks:
            if not isinstance(check, dict):
                raise ValueError("QA Automation checks must be structured objects.")
            status = str(check.get("status", "")).upper()
            if status == "PASS":
                if not str(check.get("command", "")).strip() or check.get("exit_code") != 0:
                    raise ValueError("Every passing automated check requires its exact command and exit_code 0.")
                passed += 1
            elif status == "NOT_APPLICABLE":
                if not str(check.get("reason", "")).strip():
                    raise ValueError("NOT_APPLICABLE automated checks require a reason.")
            else:
                raise ValueError("QA Automation cannot report PASS while a check is not PASS or justified NOT_APPLICABLE.")
        if not passed:
            raise ValueError("QA Automation PASS requires at least one executed passing check.")

    elif role == "QA Testing Engineer":
        application = item.get("application_verification")
        if not isinstance(application, dict):
            raise ValueError("QA Testing requires application_verification evidence.")
        app_status = str(application.get("status", "")).upper()
        if app_status == "PASS":
            if not str(application.get("artifact_path", "")).strip():
                raise ValueError("Application PASS requires the exact runnable artifact_path.")
            if str(application.get("launch_result", "")).upper() != "PASS":
                raise ValueError("Application PASS requires a successful real launch_result.")
            _require_evidence_list(application.get("workflows_exercised"), "workflows_exercised")
            _require_evidence_list(application.get("evidence"), "application verification evidence")
        elif app_status == "NOT_APPLICABLE":
            if not str(application.get("reason", "")).strip():
                raise ValueError("Application NOT_APPLICABLE requires a reason.")
            _require_evidence_list(application.get("discovery_evidence"), "application discovery_evidence")
        else:
            raise ValueError("Application verification must be PASS or evidence-backed NOT_APPLICABLE.")


def run_final_qa(gateway, task, execution):
    results = []
    for role in QA_ROLES:
        item = gateway.run_qa(role, task, execution)
        if not isinstance(item, dict):
            raise TypeError(role + " must return a structured QA result.")
        normalized = str(item.get("status", "")).upper()
        if normalized == "PASS":
            _validate_qa_pass(role, item)
        results.append({"role": role, **item})
        if normalized != "PASS":
            break
    return results
