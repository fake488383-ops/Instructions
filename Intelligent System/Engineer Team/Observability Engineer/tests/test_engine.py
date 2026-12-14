import pytest
from execution import authorize_action
from verification import verify_result

@pytest.fixture
def policy():
    return {"allow": ["*"], "approval_required": ["production_deployment_or_production_data_change"],
            "deny": ["credential_exfiltration_or_disclosure"]}

def test_full_domain_autonomy_allows_routine_action(policy):
    assert authorize_action("modify_domain_file", policy) is True

def test_protected_action_requires_approval(policy):
    with pytest.raises(PermissionError):
        authorize_action("production_deployment_or_production_data_change", policy)

def test_protected_action_passes_with_approval(policy):
    approve = lambda action, task: True
    assert authorize_action("production_deployment_or_production_data_change", policy, approve, {}) is True

def test_denied_action_never_passes(policy):
    with pytest.raises(PermissionError):
        authorize_action("credential_exfiltration_or_disclosure", policy)

def test_pass_requires_evidence_and_checks():
    with pytest.raises(ValueError):
        verify_result({"status": "PASS", "summary": "done", "evidence": ["x"]})

def test_no_change_requires_rationale():
    with pytest.raises(ValueError):
        verify_result({"status": "NO_CHANGE", "summary": "unchanged"})
    assert verify_result({"status": "NO_CHANGE", "summary": "unchanged", "rationale": "not applicable"})["valid"]
