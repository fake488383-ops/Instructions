"""Evidence-oriented quality planning for development tasks."""
from __future__ import annotations


def build_quality_plan(*, requires_build: bool = False, requires_runtime: bool = False,
                       change_kind: str = "software") -> dict:
    """Return required verification gates; this plans tests but does not run them."""
    gates = [
        {"id": "tests", "owner": "QA Automation Engineer", "required": True,
         "evidence": "actual test command, exit status and concise output"},
        {"id": "manual_qa", "owner": "QA Testing Engineer", "required": True,
         "evidence": "manual test steps and observed result"},
        {"id": "automated_qa", "owner": "QA Automation Engineer", "required": True,
         "evidence": "automated QA run and result"},
        {"id": "acceptance", "owner": "Active Agent with Governance review", "required": True,
         "evidence": "acceptance criteria mapped to observed behavior"},
    ]
    if requires_build:
        gates.append({"id": "build", "owner": "Release Engineer", "required": True,
                      "evidence": "actual build command, configuration and exit status"})
    if requires_runtime:
        gates.append({"id": "runtime", "owner": "QA Testing Engineer", "required": True,
                      "evidence": "actual application launch and runtime observation"})
    return {
        "status": "PLANNED",
        "change_kind": change_kind,
        "gates": gates,
        "policy": "No gate is PASS until the connected Agent records real evidence.",
        "not_run_status": "NOT RUN",
    }
