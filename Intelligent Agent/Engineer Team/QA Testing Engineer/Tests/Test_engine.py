import sys
from pathlib import Path

import pytest

ENGINEER_ROOT = Path(__file__).resolve().parents[1]
if str(ENGINEER_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINEER_ROOT))

from Runtime.Engine import (
    CAPABILITIES_PATH,
    CONFIG_PATH,
    INSTRUCTION_PATH,
    LOGS_PATH,
    KNOWLEDGE_PATH,
    PERMISSIONS_PATH,
    ROOT,
    _build_autonomy_contract,
    _load,
    _validate_capabilities,
    _validate_configuration,
    _validate_policy,
    authorize_action,
    build_assessment_request,
    run_task,
    verify_result,
    get_verified_capabilities,
    register_discovered_capability,
)


@pytest.fixture
def policy():
    return {
        "role": "QA Testing Engineer",
        "domain": "QA Testing",
        "autonomy": "FULL_DOMAIN_AUTONOMY",
        "allow": ["inspect_project", "modify_domain_files", "run_domain_checks", "record_discovered_capability"],
        "approval_required": ["production_deployment_or_production_data_change"],
        "deny": ["credential_exfiltration_or_disclosure"],
        "scope": {"workspace": "authorized_project_workspace"},
        "self_improvement": {
            "permitted_targets": ["Identity/Instruction.md", "Identity/Capabilities.json"]
        },
    }


@pytest.fixture
def capabilities():
    return _load(CAPABILITIES_PATH)


@pytest.fixture
def configuration():
    return _load(CONFIG_PATH)


def test_runtime_uses_exact_capitalized_project_paths():
    assert CONFIG_PATH == ROOT / "Governance" / "Configuration.json"
    assert PERMISSIONS_PATH == ROOT / "Governance" / "Permissions.json"
    assert CAPABILITIES_PATH == ROOT / "Identity" / "Capabilities.json"
    assert INSTRUCTION_PATH == ROOT / "Identity" / "Instruction.md"
    assert KNOWLEDGE_PATH == ROOT / "Knowledge"
    assert LOGS_PATH == ROOT / "Logs"
    for path in (CONFIG_PATH, PERMISSIONS_PATH, CAPABILITIES_PATH, INSTRUCTION_PATH):
        assert path.is_file()


def test_all_json_sources_load_from_exact_case_paths():
    assert isinstance(_load(CONFIG_PATH), dict)
    assert isinstance(_load(PERMISSIONS_PATH), dict)
    assert isinstance(_load(CAPABILITIES_PATH), dict)


def test_configuration_source_paths_match_real_tree(configuration):
    _validate_configuration(configuration)


def test_policy_self_improvement_targets_use_exact_case(policy):
    _validate_policy(policy)


def test_policy_rejects_lowercase_self_improvement_targets(policy):
    policy["self_improvement"]["permitted_targets"] = ["identity/instruction.md", "identity/capabilities.json"]
    with pytest.raises(RuntimeError):
        _validate_policy(policy)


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


def test_capability_catalogue_has_qa_testing_domain_categories(capabilities):
    domain = _validate_capabilities(capabilities)
    assert len(domain["starter_capability_categories"]) >= 5
    assert "qa testing_analysis" in domain["starter_capability_categories"]
    assert "manual_test_design" in domain["starter_capability_categories"]


def test_capability_discovery_workflow_is_defined(capabilities):
    domain = _validate_capabilities(capabilities)
    assert "identify_capability_gaps" in domain["discovery_workflow"]
    assert "validate_the_capability_with_a_reproducible_check_or_evidence" in domain["discovery_workflow"]


def test_capability_expansion_cannot_escalate_permissions(capabilities):
    expansion = _validate_capabilities(capabilities)["expansion_policy"]
    assert expansion["discover_on_demand"] is True
    assert expansion["validate_before_marking_verified"] is True
    assert expansion["permission_escalation_allowed"] is False
    assert expansion["permission_file_modification_allowed"] is False


def test_capability_contract_is_included_in_assessment(capabilities, policy):
    request = build_assessment_request(
        {"task_id": "test-1", "prompt": "Review qa testing"},
        policy["role"], policy["domain"], capabilities
    )
    assert request["capability_mode"] == "SELF_DISCOVERING_AND_EXPANDING"
    assert "qa testing_analysis" in request["capability_categories"]
    assert request["capability_discovery_workflow"]


def test_autonomy_contract_connects_capabilities_and_permissions(capabilities, configuration, policy):
    contract = _build_autonomy_contract(policy, capabilities, configuration)
    assert contract["mode"] == "FULL_DOMAIN_AUTONOMY"
    assert contract["capability_discovery"]["enabled"] is True
    assert contract["capability_discovery"]["expansion_policy"]["permission_escalation_allowed"] is False
    assert contract["permission_enforcement_required"] is True


def test_capability_validation_rejects_missing_catalogue(capabilities):
    capabilities["domain_capabilities"]["starter_capability_categories"] = {}
    with pytest.raises(RuntimeError):
        _validate_capabilities(capabilities)


def test_capability_validation_rejects_permission_escalation(capabilities):
    capabilities["domain_capabilities"]["expansion_policy"]["permission_escalation_allowed"] = True
    with pytest.raises(RuntimeError):
        _validate_capabilities(capabilities)


def test_pass_requires_checks_evidence_and_self_test():
    with pytest.raises(ValueError):
        verify_result({"status": "PASS", "summary": "done", "evidence": ["x"]}, "QA Testing Engineer")


def test_no_change_requires_rationale():
    with pytest.raises(ValueError):
        verify_result({"status": "NO_CHANGE", "summary": "unchanged"})
    assert verify_result({
        "status": "NO_CHANGE", "summary": "unchanged", "rationale": "No QA Testing change was needed"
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
    assert verify_result(result, "Backend Engineer")["valid"]


def test_domain_engine_pass_without_self_test_is_rejected():
    result = {
        "status": "PASS", "summary": "Domain work completed",
        "checks_executed": ["unit tests"], "evidence": ["artifacts/unit-test-results.txt"],
    }
    with pytest.raises(ValueError):
        verify_result(result, "Backend Engineer")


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
            "scope_assessment": {
                "decision": "APPLICABLE", "reason": "Project has user-visible behavior to validate.",
                "evidence": ["artifacts/project-scope-review.txt"]
            },
            "application_discovery": {
                "complete": True, "targets": [{"kind": "api", "path": "Backend/api.py"}],
                "searched_paths": ["workspace/**"]
            }
        },
    }
    assert verify_result(result, "QA Testing Engineer")["valid"]


def test_manual_qa_can_report_contextual_not_applicable_without_launch():
    result = {
        "status": "PASS", "summary": "No testable application exists in this workspace.",
        "checks_executed": ["workspace and target discovery"],
        "evidence": ["artifacts/workspace-discovery.txt"],
        "final_qa": {
            "kind": "MANUAL_FINAL_QA", "outcome": "PASS",
            "checks": ["workspace and target discovery"],
            "evidence": ["artifacts/workspace-discovery.txt"],
            "scope_assessment": {
                "decision": "NOT_APPLICABLE",
                "reason": "No product source, UI or runnable application target exists.",
                "evidence": ["artifacts/workspace-discovery.txt"]
            },
            "application_discovery": {
                "complete": True, "targets": [],
                "searched_paths": ["workspace/**"]
            }
        }
    }
    assert verify_result(result, "QA Testing Engineer")["valid"]


def test_manual_qa_rejects_desktop_exe_without_launch_evidence():
    result = {
        "status": "PASS", "summary": "Manual QA passed",
        "checks_executed": ["manual checks"], "evidence": ["artifacts/manual.txt"],
        "final_qa": {
            "kind": "MANUAL_FINAL_QA", "outcome": "PASS",
            "checks": ["manual checks"], "evidence": ["artifacts/manual.txt"],
            "scope_assessment": {"decision": "APPLICABLE", "reason": "Desktop UI exists."},
            "application_discovery": {
                "complete": True, "targets": [{"kind": "desktop_app", "path": "dist/App.exe"}],
                "searched_paths": ["workspace/**"]
            }
        }
    }
    with pytest.raises(ValueError):
        verify_result(result, "QA Testing Engineer")


def test_manual_qa_requires_exact_exe_launch_command_and_checks():
    command = "dist/App.exe"
    result = {
        "status": "PASS", "summary": "Desktop manual QA passed",
        "checks_executed": ["launch", "UI", "workflow"], "evidence": ["artifacts/manual.txt"],
        "final_qa": {
            "kind": "MANUAL_FINAL_QA", "outcome": "PASS",
            "checks": ["launch", "UI", "workflow"], "evidence": ["artifacts/manual.txt"],
            "scope_assessment": {"decision": "APPLICABLE", "reason": "Desktop app is in scope."},
            "application_discovery": {
                "complete": True, "targets": [{"kind": "desktop_app", "path": command}],
                "searched_paths": ["workspace/**"]
            },
            "commands": [command],
            "application_validation": {
                "status": "PASS", "target_path": command, "command": command,
                "checks": ["startup", "UI controls"], "evidence": ["artifacts/launch.log"]
            }
        }
    }
    assert verify_result(result, "QA Testing Engineer")["valid"]

def test_manual_qa_rejects_missing_scope_assessment():
    result = {
        "status": "PASS", "summary": "Manual QA passed",
        "checks_executed": ["manual checks"], "evidence": ["artifacts/manual.txt"],
        "final_qa": {
            "kind": "MANUAL_FINAL_QA", "outcome": "PASS",
            "checks": ["manual checks"], "evidence": ["artifacts/manual.txt"]
        }
    }
    with pytest.raises(ValueError):
        verify_result(result, "QA Testing Engineer")



def _capability_record(**overrides):
    record = {
        "capability_id": "qa testing-event-modeling",
        "name": "QA Testing Domain Capability",
        "category": "manual_test_design",
        "description": "Model domain events and their interactions for qa testing decisions.",
        "source": "QA Testing task research and project design review",
        "status": "VERIFIED",
        "validation_evidence": ["tests/event_model_validation.txt"],
        "limitations": ["Validated only for the current project context"],
        "confidence": "high",
    }
    record.update(overrides)
    return record


def test_register_verified_capability_persists_and_is_retrievable(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    saved = register_discovered_capability(_capability_record(), policy, target)
    assert saved["status"] == "VERIFIED"
    assert len(get_verified_capabilities(target)) == 1
    persisted = __import__("json").loads(target.read_text(encoding="utf-8"))
    assert persisted["domain_capabilities"]["discovered_capabilities"][0]["capability_id"] == "qa testing-event-modeling"


def test_unverified_capability_is_persisted_but_not_reused(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    record = _capability_record(status="UNVERIFIED", validation_evidence=[])
    saved = register_discovered_capability(record, policy, target)
    assert saved["status"] == "UNVERIFIED"
    assert get_verified_capabilities(target) == []


def test_verified_capability_without_evidence_is_rejected(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    with pytest.raises(ValueError):
        register_discovered_capability(_capability_record(validation_evidence=[]), policy, target)
    assert get_verified_capabilities(target) == []


def test_duplicate_capability_name_is_rejected(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    register_discovered_capability(_capability_record(), policy, target)
    duplicate = _capability_record(capability_id="qa testing-event-modeling-v2", name=" event modeling ")
    with pytest.raises(ValueError):
        register_discovered_capability(duplicate, policy, target)


def test_capability_update_increments_version_and_preserves_created_at(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    first = register_discovered_capability(_capability_record(), policy, target)
    second = register_discovered_capability(
        _capability_record(description="Updated after a second validated review."), policy, target
    )
    assert second["version"] == 2
    assert second["created_at"] == first["created_at"]


def test_capability_registry_rejects_unknown_domain_category(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    with pytest.raises(ValueError):
        register_discovered_capability(_capability_record(category="security_engineering"), policy, target)


def test_capability_registry_requires_explicit_permission(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    policy["allow"].remove("record_discovered_capability")
    with pytest.raises(PermissionError):
        register_discovered_capability(_capability_record(), policy, target)


def test_capability_registry_failed_staged_write_preserves_original(tmp_path, policy, capabilities, monkeypatch):
    target = tmp_path / "Capabilities.json"
    original = __import__("json").dumps(capabilities)
    target.write_text(original, encoding="utf-8")
    import Runtime.Engine as engine
    def fail_replace(source, destination):
        raise OSError("simulated atomic replacement failure")
    monkeypatch.setattr(engine.os, "replace", fail_replace)
    with pytest.raises(OSError):
        register_discovered_capability(_capability_record(), policy, target)
    assert target.read_text(encoding="utf-8") == original
    assert list(tmp_path.glob("*.tmp")) == []


def test_capability_registry_does_not_modify_permissions_file(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    before = __import__("json").dumps(policy, sort_keys=True)
    register_discovered_capability(_capability_record(), policy, target)
    assert __import__("json").dumps(policy, sort_keys=True) == before



def test_configuration_declares_runtime_persistence_and_reuse(configuration):
    registry = configuration["capability_activation"]["registry"]
    assert registry["persist_discovered_capabilities"] is True
    assert registry["reuse_verified_capabilities_in_task_assessment"] is True
    assert registry["atomic_write_and_preserve_existing_registry_on_failure"] is True
    _validate_configuration(configuration)


def test_configuration_rejects_disabled_capability_persistence(configuration):
    configuration["capability_activation"]["registry"]["persist_discovered_capabilities"] = False
    with pytest.raises(RuntimeError):
        _validate_configuration(configuration)



def test_verified_capabilities_are_included_in_future_task_assessment(tmp_path, policy, capabilities):
    target = tmp_path / "Capabilities.json"
    target.write_text(__import__("json").dumps(capabilities), encoding="utf-8")
    register_discovered_capability(_capability_record(), policy, target)
    updated = _load(target)
    assessment = build_assessment_request(
        {"task_id": "reuse-1", "prompt": "Design event-driven components"},
        "QA Testing Engineer", "QA Testing", updated
    )
    assert assessment["verified_discovered_capabilities"][0]["capability_id"] == "qa testing-event-modeling"


def test_autonomous_test_discovery_finds_engineer_owned_tests():
    from Runtime.Engine import discover_relevant_tests
    plan = discover_relevant_tests(["Runtime/Engine.py"])
    assert plan["selection"] == "FULL_ENGINEER_SUITE"
    assert plan["test_files"]
    assert all(path.name.casefold().startswith("test_") for path in plan["test_files"])
    assert all((ROOT / "Tests").resolve() in path.parents for path in plan["test_files"])


def test_autonomous_test_runner_executes_discovered_suite(policy, monkeypatch):
    import Runtime.Engine as engine
    from types import SimpleNamespace
    captured = {}
    def fake_run(command, **kwargs):
        captured["command"] = command
        captured["kwargs"] = kwargs
        return SimpleNamespace(returncode=0, stdout="35 passed", stderr="")
    monkeypatch.setattr(engine.subprocess, "run", fake_run)
    result = engine.run_autonomous_tests(policy, ["Runtime/Engine.py"])
    assert result["status"] == "PASS"
    assert result["evidence"][0]["exit_code"] == 0
    assert "pytest" in captured["command"]
    assert "python_files=Test_*.py,test_*.py,*_test.py" in captured["command"]
    assert captured["kwargs"]["cwd"] == str(ROOT)


def test_autonomous_test_runner_reports_failure_evidence(policy, monkeypatch):
    import Runtime.Engine as engine
    from types import SimpleNamespace
    monkeypatch.setattr(engine.subprocess, "run", lambda *args, **kwargs: SimpleNamespace(returncode=1, stdout="1 failed", stderr="traceback"))
    result = engine.run_autonomous_tests(policy)
    assert result["status"] == "FAIL"
    assert result["evidence"][0]["stderr"] == "traceback"


def test_autonomous_test_runner_requires_domain_test_permission(policy):
    from Runtime.Engine import run_autonomous_tests
    policy["allow"].remove("run_domain_checks")
    with pytest.raises(PermissionError):
        run_autonomous_tests(policy)


def test_autonomous_test_runner_reports_no_tests(policy, monkeypatch):
    import Runtime.Engine as engine
    monkeypatch.setattr(engine, "discover_relevant_tests", lambda changed_files=None: {"test_files": [], "selection": "FULL_ENGINEER_SUITE", "reason": "empty", "changed_files_considered": []})
    result = engine.run_autonomous_tests(policy)
    assert result["status"] == "NO_TESTS"
    assert result["evidence"] == []


def test_run_task_automatically_runs_self_tests(policy, capabilities, configuration, monkeypatch):
    import Runtime.Engine as engine
    monkeypatch.setattr(engine, "_load", lambda path: {
        engine.CONFIG_PATH: configuration,
        engine.PERMISSIONS_PATH: policy,
        engine.CAPABILITIES_PATH: capabilities,
    }[Path(path)])
    monkeypatch.setattr(engine, "run_autonomous_tests", lambda policy, changed_files=None: {
        "status": "PASS", "summary": "All tests passed.",
        "checks": ["Tests/Test_engine.py"], "evidence": [{"exit_code": 0}],
        "selection": {"selection": "FULL_ENGINEER_SUITE"},
    })
    from types import SimpleNamespace
    monkeypatch.setattr(engine, "INSTRUCTION_PATH", SimpleNamespace(read_text=lambda **kwargs: "instructions"))
    result = engine.run_task(
        {"task_id": "auto-test-hook", "prompt": "Validate qa testing changes"},
        {
            "status": "PASS", "summary": "QA Testing task completed",
            "checks_executed": ["qa testing implementation"],
            "evidence": [{"execution": "connected IDE agent"}],
            "changed_files": ["Runtime/Engine.py"],
        },
    )
    assert result["status"] == "PASS"
    assert result["self_test"]["outcome"] == "PASS"
    assert "QA Testing Engineer autonomous pytest suite" in result["checks_executed"]


def test_run_task_cannot_report_pass_when_autonomous_tests_fail(policy, capabilities, configuration, monkeypatch):
    import Runtime.Engine as engine
    monkeypatch.setattr(engine, "_load", lambda path: {
        engine.CONFIG_PATH: configuration,
        engine.PERMISSIONS_PATH: policy,
        engine.CAPABILITIES_PATH: capabilities,
    }[Path(path)])
    monkeypatch.setattr(engine, "run_autonomous_tests", lambda policy, changed_files=None: {
        "status": "FAIL", "summary": "A regression test failed.",
        "checks": ["Tests/Test_engine.py"], "evidence": [{"exit_code": 1}],
        "selection": {"selection": "FULL_ENGINEER_SUITE"},
    })
    from types import SimpleNamespace
    monkeypatch.setattr(engine, "INSTRUCTION_PATH", SimpleNamespace(read_text=lambda **kwargs: "instructions"))
    result = engine.run_task(
        {"task_id": "auto-test-fail", "prompt": "Validate qa testing changes"},
        {
            "status": "PASS", "summary": "QA Testing task completed",
            "checks_executed": ["qa testing implementation"],
            "evidence": [{"execution": "connected IDE agent"}],
            "changed_files": ["Runtime/Engine.py"],
        },
    )
    assert result["status"] == "FAIL"
    assert result["self_test"]["outcome"] == "FAIL"



def test_capability_validator_rejects_malformed_discovered_records(capabilities):
    domain = capabilities["domain_capabilities"]
    domain["discovered_capabilities"] = ["not-a-record"]
    with pytest.raises(RuntimeError):
        _validate_capabilities(capabilities)


def test_capability_validator_rejects_verified_record_without_evidence(capabilities):
    domain = capabilities["domain_capabilities"]
    domain["discovered_capabilities"] = [{
        "capability_id": "qa testing-event-modeling",
        "name": "QA Testing Domain Capability",
        "category": "manual_test_design",
        "description": "Model domain events.",
        "source": "QA Testing review",
        "status": "VERIFIED",
        "validation_evidence": [],
    }]
    with pytest.raises(RuntimeError):
        _validate_capabilities(capabilities)


def test_capability_validator_rejects_duplicate_registry_records(capabilities):
    domain = capabilities["domain_capabilities"]
    record = {
        "capability_id": "qa testing-event-modeling",
        "name": "QA Testing Domain Capability",
        "category": "manual_test_design",
        "description": "Model domain events.",
        "source": "QA Testing review",
        "status": "UNVERIFIED",
        "validation_evidence": [],
    }
    domain["discovered_capabilities"] = [record, dict(record, capability_id="qa testing-event-modeling-v2")]
    with pytest.raises(RuntimeError):
        _validate_capabilities(capabilities)


def test_capability_validator_enforces_future_expansion_safety(capabilities):
    capabilities["domain_capabilities"]["expansion_policy"]["runtime_persistence_required"] = False
    with pytest.raises(RuntimeError):
        _validate_capabilities(capabilities)



def test_autonomous_discovery_finds_capitalized_test_engine_filename():
    from Runtime.Engine import discover_relevant_tests
    plan = discover_relevant_tests()
    assert any(path.name == "Test_engine.py" for path in plan["test_files"])


def test_engineer_role_and_full_domain_capability_catalogue(capabilities):
    document = _load(CAPABILITIES_PATH)
    assert document["role"] == "QA Testing Engineer"
    domain = _validate_capabilities(document)
    assert set(["test_strategy","manual_test_design","exploratory_testing","acceptance_validation","defect_reproduction","manual_final_qa"]) <= set(domain["starter_capability_categories"])
    assert len(domain["starter_capability_categories"]) >= 6
    assert domain["mode"] == "SELF_DISCOVERING_AND_EXPANDING"
