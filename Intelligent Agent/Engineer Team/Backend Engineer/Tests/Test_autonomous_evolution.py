"""Tests for Backend Autonomous Evolution."""
import importlib.util
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
MANAGER=ROOT/"Autonomous Evolution"/"Evolution_Manager.py"

def _manager():
    spec=importlib.util.spec_from_file_location("backend_evolution_manager",MANAGER)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module

def test_all_eight_capabilities_run():
    result=_manager().run_evolution({"task":"Review Backend API","evidence":["tests/api.txt"],"failures":["sample failure"]})
    assert len(result["modules_executed"])==8
    assert result["modules_executed"][-1]=="Self-Validation"
    assert result["validation"]["valid"] is True

def test_empty_context_is_rejected():
    try: _manager().run_evolution({})
    except ValueError: return
    raise AssertionError("empty context must be rejected")

def test_modules_have_independent_engine_files():
    for name in _manager().MODULES+("Self-Validation",):
        assert (ROOT/"Autonomous Evolution"/name/"Engine.py").is_file()

def test_evolution_only_returns_proposals():
    result=_manager().run_evolution({"task":"Improve reliability","evidence":["test-results.txt"]})
    assert result["execution_boundary"]=="PROPOSALS_ONLY_CONNECTED_AGENT_PERFORMS_AUTHORIZED_CHANGES"
    assert result["status"] in {"PROPOSALS_READY_FOR_ENGINEER_REVIEW","NO_CHANGE"}
