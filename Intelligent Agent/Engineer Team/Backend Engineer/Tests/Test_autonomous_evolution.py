"""Tests for direct-file Backend Autonomous Evolution and Evaluation."""
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def _load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module
def test_all_evolution_capabilities_run_as_direct_files():
    folder=ROOT/"Autonomous Evolution"
    manager=_load(folder/"Evolution_Manager.py","evolution_manager_test")
    result=manager.run_evolution({"task":"Review Backend API","evidence":["tests/api.txt"],"failures":["sample failure"]})
    assert len(result["modules_executed"])==8
    assert result["modules_executed"][-1]=="Self_Validation"
    assert result["validation"]["valid"] is True
    assert all((folder/(name+".py")).is_file() for name in manager.MODULES+("Self_Validation",))
    assert not any(path.is_dir() for path in folder.iterdir())
def test_evolution_rejects_empty_context():
    manager=_load(ROOT/"Autonomous Evolution"/"Evolution_Manager.py","evolution_empty_test")
    try: manager.run_evolution({})
    except ValueError: return
    raise AssertionError("empty context must be rejected")
def test_evaluation_uses_direct_files():
    folder=ROOT/"Autonomous Evaluation"
    manager=_load(folder/"Evaluation_Manager.py","evaluation_manager_test")
    result=manager.run_evaluation({"performance_metrics":{"latency_ms":120},"evidence":["metrics.json"]})
    assert len(result["evaluations"])==5
    assert all((folder/(name+".py")).is_file() for name in manager.MODULES)
    assert not any(path.is_dir() for path in folder.iterdir())
