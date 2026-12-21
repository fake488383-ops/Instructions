"""Tests for persistent Backend Autonomous Evolution."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVOLUTION = ROOT / "Autonomous Evolution"
MANAGER = EVOLUTION / "Evolution_Manager.py"
MEMORY = EVOLUTION / "Memory.py"


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _manager():
    return _load(MANAGER, "backend_evolution_manager")


def test_all_eight_capabilities_run(tmp_path):
    result = _manager().run_evolution({
        "task": "Review Backend API",
        "evidence": ["tests/api.txt"],
        "failures": ["sample failure"],
        "memory_path": str(tmp_path / "memory.sqlite3")
    })
    assert len(result["modules_executed"]) == 8
    assert result["modules_executed"][-1] == "Self-Validation"
    assert result["validation"]["valid"] is True


def test_empty_context_is_rejected():
    try:
        _manager().run_evolution({})
    except ValueError:
        return
    raise AssertionError("empty context must be rejected")


def test_capability_files_are_flat_and_memory_is_one_file():
    assert MEMORY.is_file()
    for name in _manager().MODULES + ("Self-Validation",):
        assert (EVOLUTION / (name + ".py")).is_file()
        assert not (EVOLUTION / name).exists()


def test_memory_persists_experiences_lessons_and_performance(tmp_path):
    memory = _load(MEMORY, "backend_memory").MemoryStore(tmp_path / "memory.sqlite3")
    experience_id = memory.record_experience(
        "Build API endpoint", "Endpoint passed integration tests", "PASS",
        evidence=["pytest:12 passed"]
    )
    memory.record_lesson(
        "Validate request schema before business logic",
        ["pytest:test_request_validation"], source_experience_id=experience_id, verified=True
    )
    memory.record_lesson("Unverified idea", ["notes:idea"], verified=False)
    memory.record_performance("Build API endpoint", {"duration_seconds": 4.2, "tests_passed": 12})
    restored = _load(MEMORY, "backend_memory").MemoryStore(tmp_path / "memory.sqlite3")
    context = restored.get_context()
    assert len(context["experiences"]) == 1
    assert len(context["lessons"]) == 1
    assert context["lessons"][0]["lesson"].startswith("Validate request")
    assert len(context["performance"]) == 1


def test_manager_records_only_completed_outcomes_and_verified_lessons(tmp_path):
    result = _manager().run_evolution({
        "task": "Improve Backend validation",
        "evidence": ["test-report.txt"],
        "memory_path": str(tmp_path / "memory.sqlite3"),
        "completed_outcome": {
            "status": "PASS", "outcome": "All validation tests passed",
            "evidence": ["pytest:all-pass"]
        },
        "validated_lessons": [
            {"lesson": "Keep schema validation at the API boundary", "verified": True, "evidence": ["pytest:test_schema"]},
            {"lesson": "Unverified suggestion", "verified": False, "evidence": []}
        ],
        "performance_metrics": {"tests_passed": 8}
    })
    assert result["memory"]["saved_this_run"] == {
        "experience": True, "lessons": 1, "performance": True
    }
    assert result["memory"]["record_counts"] == {
        "experiences": 1, "lessons": 1, "performance": 1
    }


def test_evolution_rejects_cross_domain_context(tmp_path):
    try:
        _manager().run_evolution({
            "domain": "Frontend", "task": "Build a page",
            "memory_path": str(tmp_path / "memory.sqlite3")
        })
    except ValueError:
        return
    raise AssertionError("Backend evolution must reject another domain")


def test_evolution_only_analyzes_and_records_evidence(tmp_path):
    result = _manager().run_evolution({
        "task": "Improve service reliability",
        "evidence": ["test-results.txt"],
        "capability_gaps": ["idempotency analysis"],
        "memory_path": str(tmp_path / "memory.sqlite3")
    })
    assert result["execution_boundary"].startswith("ANALYSIS_AND_EVIDENCE_BACKED_MEMORY_ONLY")
    assert result["capability_expansion"]["proposals_only"] is True
    assert result["status"] in {"PROPOSALS_READY_FOR_ENGINEER_REVIEW", "NO_CHANGE"}
