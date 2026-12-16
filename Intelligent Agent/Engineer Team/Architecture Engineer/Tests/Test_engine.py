import pytest

from runtime.engine import authorize_action, verify_result


@pytest.fixture
def policy():
    return {
        "allow": ["inspect_project", "modify_domain_files", "run_domain_checks"],
        "approval_required": ["production_deployment_or_production_data_change"],
        "deny": ["credential_exfiltration_or_disclosure"],
    }


def test_full_domain_autonomy_allows_explicit_domain_action(policy):
    assert authorize_action("modify_domain_files", policy) is True


def test_unlisted_action_is_rejected(policy):
    with pytest.raises(PermissionError):
        authorize_action("unlisted_action", policy)


def test_protected_action_requires_approval(policy):
    with pytest.raises(PermissionError):
        authorize_action("production_deployment_or_production_data_change", policy)


def test_protected_action_passes_with_explicit_approval(policy):
    approve = lambda action, task: True
    assert authorize_action("production_deployment_or_production_data_change", policy, approve, {}) is True


def test_denied_action_never_passes_even_with_approval(policy):
    approve = lambda action, task: True
    with pytest.raises(PermissionError):
        authorize_action("credential_exfiltration_or_disclosure", policy, approve, {})


def test_pass_requires_checks_evidence_and_self_test():
    with pytest.raises(ValueError):
        verify_result({"status": "PASS", "summary": "done", "evidence": ["x"]}, "Architecture Engineer")


def test_no_change_requires_rationale():
    with pytest.raises(ValueError):
        verify_result({"status": "NO_CHANGE", "summary": "unchanged"})
    assert verify_result({
        "status": "NO_CHANGE", "summary": "unchanged", "rationale": "No Architecture change was needed"
    })["valid"]


def test_domain_engine_pass_requires_own_self_test():
    result = {
        "status": "PASS", "summary": "Domain work completed",
        "checks_executed": ["unit tests"], "evidence": ["artifacts/unit-test-results.txt"],
        "self_test": {
            "outcome": "PASS", "checks": ["unit tests"],
            "evidence": ["artifacts/unit-test-results.txt"],
        },
    }
    assert verify_result(result, "Architecture Engineer")["valid"]


def test_domain_engine_pass_without_self_test_is_rejected():
    result = {
        "status": "PASS", "summary": "Domain work completed",
        "checks_executed": ["unit tests"], "evidence": ["artifacts/unit-test-results.txt"],
    }
    with pytest.raises(ValueError):
        verify_result(result, "Architecture Engineer")


def test_automation_qa_requires_automated_final_qa():
    result = {
        "status": "PASS", "summary": "Automated final QA passed",
        "checks_executed": ["pytest regression suite"], "evidence": ["artifacts/pytest.xml"],
        "final_qa": {
            "kind": "AUTOMATED_FINAL_QA", "outcome": "PASS",
            "checks": ["pytest regression suite"], "evidence": ["artifacts/pytest.xml"],
        },
    }
    assert verify_result(result, "QA Automation Engineer")["valid"]


def test_manual_qa_requires_manual_final_qa():
    result = {
        "status": "PASS", "summary": "Manual final QA passed",
        "checks_executed": ["launch and UI workflow"], "evidence": ["artifacts/ui-test-notes.txt"],
        "final_qa": {
            "kind": "MANUAL_FINAL_QA", "outcome": "PASS",
            "checks": ["launch and UI workflow"], "evidence": ["artifacts/ui-test-notes.txt"],
        },
    }
    assert verify_result(result, "QA Testing Engineer")["valid"]
