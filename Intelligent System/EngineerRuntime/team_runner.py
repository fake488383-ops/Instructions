"""Fixed-order assessment runner for all 25 Engineer packages."""
from __future__ import annotations
import importlib.util
import sys
from pathlib import Path
from typing import Iterable

SYSTEM_ROOT = Path(__file__).resolve().parents[1]
TEAM_ROOT = SYSTEM_ROOT / "Engineer Team"
ENGINEER_ORDER = [
    "AI-ML Engineer",
    "Architecture Engineer",
    "Backend Engineer",
    "Blockchain Engineer",
    "Cross-Platform Engineer",
    "Database Engineer",
    "DevOps Engineer",
    "Digital Twin Engineer",
    "Frontend Engineer",
    "Geospatial Systems Engineer",
    "Governance Engineer",
    "Knowledge Engineer",
    "Networking Engineer",
    "Observability Engineer",
    "Performance Engineer",
    "Privacy Engineer",
    "Quantum Computing Engineer",
    "Release Engineer",
    "Reliability Engineer",
    "Robotics Engineer",
    "Security Engineer",
    "Sustaining Engineer",
    "UI-UX Engineer",
    "QA Automation Engineer",
    "QA Testing Engineer"
]
PACKAGE_SLUGS = [
    "ai_ml_engineer",
    "architecture_engineer",
    "backend_engineer",
    "blockchain_engineer",
    "cross_platform_engineer",
    "database_engineer",
    "devops_engineer",
    "digital_twin_engineer",
    "frontend_engineer",
    "geospatial_systems_engineer",
    "governance_engineer",
    "knowledge_engineer",
    "networking_engineer",
    "observability_engineer",
    "performance_engineer",
    "privacy_engineer",
    "quantum_computing_engineer",
    "release_engineer",
    "reliability_engineer",
    "robotics_engineer",
    "security_engineer",
    "sustaining_engineer",
    "ui_ux_engineer",
    "qa_automation_engineer",
    "qa_testing_engineer"
]

def _load_engine(index: int):
    role=ENGINEER_ORDER[index]
    slug=PACKAGE_SLUGS[index]
    path=TEAM_ROOT / role / "src" / slug / "engine.py"
    if not path.is_file():
        raise FileNotFoundError(f"Missing executable engine for {role}: {path}")
    module_name=f"_intelligent_system_engineer_{index}"
    spec=importlib.util.spec_from_file_location(module_name,path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {role} engine")
    module=importlib.util.module_from_spec(spec)
    sys.modules[module_name]=module
    spec.loader.exec_module(module)
    return module

def run_all_assessments(task: str, changed_files: Iterable[str] = ()) -> dict:
    if not isinstance(task,str) or not task.strip():
        raise ValueError("task must be a non-empty string")
    results=[]
    files=list(changed_files)
    for index,role in enumerate(ENGINEER_ORDER):
        module=_load_engine(index)
        assessment=module.assess_task(task,files)
        results.append(assessment.to_dict())
    return {
        "team_size":len(ENGINEER_ORDER),
        "completed_assessments":len(results),
        "assessment_order":ENGINEER_ORDER,
        "results":results,
        "execution_mode":"sequential_fixed_order",
        "runtime_status":"ASSESSMENT_FOUNDATION_AVAILABLE",
        "limitations":[
            "This runner performs domain triage and evidence-contract checks only.",
            "It does not implement project changes, invoke external tools, or run QA.",
            "REVIEW_REQUIRED is not proof that work is complete; NO_DOMAIN_MATCH is not a substitute for professional review."
        ]
    }
