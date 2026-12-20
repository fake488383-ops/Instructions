"""Operational orchestration runtime for the Intelligent Agent domain.

Host actions are supplied through explicit adapters by the connected IDE AI Agent.
No adapter call is treated as successful without structured evidence.
"""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Callable
from uuid import uuid4

DOMAIN_ENGINEERS = (
    "Architecture Engineer", "UI-UX Engineer", "AI-ML Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer", "DevOps Engineer",
    "Digital Twin Engineer", "Frontend Engineer", "Geospatial Systems Engineer",
    "Governance Engineer", "Knowledge Engineer", "Networking Engineer", "Observability Engineer",
    "Performance Engineer", "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer", "Sustaining Engineer",
)
QA_ENGINEERS = ("QA Automation Engineer", "QA Testing Engineer")
ALL_ENGINEERS = DOMAIN_ENGINEERS + QA_ENGINEERS

class BrainExecutionError(RuntimeError):
    """Raised when a required orchestration operation lacks evidence or fails."""

@dataclass(frozen=True)
class BrainAdapters:
    activate_engineer: Callable[[str, dict[str, Any]], dict[str, Any]]
    collect_assessment: Callable[[str, dict[str, Any], dict[str, Any]], dict[str, Any]]
    execute_engineer: Callable[[str, dict[str, Any], dict[str, Any]], dict[str, Any]]
    run_qa: Callable[[str, dict[str, Any], dict[str, Any]], dict[str, Any]]
    monitor_audit: Callable[[dict[str, Any], dict[str, Any]], dict[str, Any]]

class IntelligentBrain:
    """Activates and coordinates Engineers; Monitor remains independent."""
    def __init__(self, adapters: BrainAdapters, max_workers: int = 25):
        if not isinstance(adapters, BrainAdapters):
            raise TypeError("Explicit BrainAdapters are required; no implicit/no-op execution is allowed.")
        self.adapters = adapters
        self.max_workers = max(1, min(int(max_workers), 25))

    @staticmethod
    def create_task(prompt: str) -> dict[str, Any]:
        clean = str(prompt).strip()
        if not clean:
            raise ValueError("Task prompt must not be empty.")
        return {"task_id": f"IA-{uuid4().hex[:12].upper()}", "prompt": clean,
                "status": "RECEIVED", "created_at": datetime.now(timezone.utc).isoformat(),
                "activated_engineers": [], "assessment_reports": {}, "engineer_reports": {},
                "qa_reports": {}, "evidence": []}

    def _parallel(self, roles: tuple[str, ...], operation: Callable[[str], dict[str, Any]]) -> dict[str, dict[str, Any]]:
        results: dict[str, dict[str, Any]] = {}
        failures: list[str] = []
        with ThreadPoolExecutor(max_workers=min(self.max_workers, len(roles) or 1)) as pool:
            futures = {pool.submit(operation, role): role for role in roles}
            for future in as_completed(futures):
                role = futures[future]
                try:
                    result = future.result()
                    if not isinstance(result, dict) or not result:
                        raise BrainExecutionError("Adapter returned no structured evidence.")
                    results[role] = result
                except Exception as exc:
                    failures.append(f"{role}: {type(exc).__name__}: {exc}")
        if failures:
            raise BrainExecutionError("Required operation failed: " + " | ".join(sorted(failures)))
        return {role: results[role] for role in roles}

    def orchestrate_task(self, prompt: str) -> dict[str, Any]:
        task = self.create_task(prompt)
        task["status"] = "ACTIVATING_ENGINEERS"
        activations = self._parallel(ALL_ENGINEERS, lambda role: self.adapters.activate_engineer(role, task))
        task["activated_engineers"] = list(ALL_ENGINEERS)
        task["evidence"].append({"stage": "activation", "results": activations})

        task["status"] = "COLLECTING_ASSESSMENTS"
        assessments = self._parallel(ALL_ENGINEERS, lambda role: self.adapters.collect_assessment(role, task, activations[role]))
        if len(assessments) != 25:
            raise BrainExecutionError("25/25 assessment gate not satisfied; implementation is prohibited.")
        task["assessment_reports"] = assessments
        task["status"] = "ASSESSMENT_GATE_PASSED"

        selected = []
        for role in DOMAIN_ENGINEERS:
            report = assessments[role]
            applicability = str(report.get("applicability", "")).upper()
            if applicability == "APPLICABLE" or report.get("implementation_required") is True:
                selected.append(role)
            elif applicability != "NOT_APPLICABLE":
                raise BrainExecutionError(f"{role} must explicitly report APPLICABLE or NOT_APPLICABLE.")
        task["selected_engineers"] = selected

        task["status"] = "EXECUTING_DOMAIN_WORK"
        executions = self._parallel(tuple(selected), lambda role: self.adapters.execute_engineer(role, task, assessments[role])) if selected else {}
        task["engineer_reports"] = executions
        task["evidence"].append({"stage": "domain_execution", "results": executions})

        task["status"] = "INDEPENDENT_QA"
        qa = self._parallel(QA_ENGINEERS, lambda role: self.adapters.run_qa(role, task, executions))
        task["qa_reports"] = qa
        task["evidence"].append({"stage": "qa", "results": qa})

        task["status"] = "MONITOR_AUDIT"
        audit = self.adapters.monitor_audit(task, {"activations": activations, "assessments": assessments,
                                                    "engineer_reports": executions, "qa_reports": qa})
        if not isinstance(audit, dict) or not audit:
            raise BrainExecutionError("Monitor audit returned no structured evidence.")
        task["monitor_audit"] = audit
        task["evidence"].append({"stage": "monitor_audit", "result": audit})
        task["status"] = "COMPLETED" if str(audit.get("status", "")).upper() == "PASS" else "BLOCKED"
        return task
