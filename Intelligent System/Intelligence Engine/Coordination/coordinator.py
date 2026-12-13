from typing import Any, Protocol

DOMAIN_ENGINEERS = [
    "AI-ML Engineer", "Architecture Engineer", "Backend Engineer",
    "Blockchain Engineer", "Cross-Platform Engineer", "Database Engineer",
    "DevOps Engineer", "Digital Twin Engineer", "Frontend Engineer",
    "Geospatial Systems Engineer", "Governance Engineer", "Knowledge Engineer",
    "Networking Engineer", "Observability Engineer", "Performance Engineer",
    "Privacy Engineer", "Quantum Computing Engineer", "Release Engineer",
    "Reliability Engineer", "Robotics Engineer", "Security Engineer",
    "Sustaining Engineer", "UI-UX Engineer",
]
QA_ENGINEERS = ["QA Automation Engineer", "QA Testing Engineer"]
ENGINEER_ORDER = DOMAIN_ENGINEERS + QA_ENGINEERS


class AgentAdapter(Protocol):
    """Host adapter contract. Every success must contain fresh, auditable evidence."""

    def health(self) -> dict[str, Any]: ...
    def mcp_health(self) -> dict[str, Any]: ...
    def readiness_audit(self) -> dict[str, Any]: ...
    def repair_readiness(self, issue: dict[str, Any]) -> dict[str, Any]: ...
    def assess(self, name: str, task: dict) -> dict[str, Any]: ...
    def execute_domain(self, name: str, task: dict) -> dict[str, Any]: ...
    def assign_correction(self, issue: dict[str, Any], task: dict) -> dict[str, Any]: ...
    def qa_automation(self, task: dict) -> dict[str, Any]: ...
    def qa_testing(self, task: dict) -> dict[str, Any]: ...
    def recover(self, failure: dict[str, Any]) -> dict[str, Any]: ...


class Coordinator:
    def __init__(self, agent):
        self.agent = agent

    def assess_one(self, name, task):
        result = self.agent.assess(name, task)
        if not isinstance(result, dict):
            raise TypeError(f"{name} assessment must return an object")
        status = str(result.get("status", "")).upper()
        if status not in {"RELEVANT", "WORK_REQUIRED", "NO CHANGE REQUIRED", "BLOCKED"}:
            raise ValueError(f"Invalid assessment from {name}: {status}")
        evidence = result.get("evidence") or result.get("activation_evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            raise ValueError(f"{name} did not provide live activation/assessment evidence.")
        return {"engineer": name, **result, "status": status, "evidence": evidence}

    def assess_all(self, task):
        return [self.assess_one(name, task) for name in ENGINEER_ORDER]

    def execute_one(self, name, task):
        result = self.agent.execute_domain(name, task)
        if not isinstance(result, dict):
            raise TypeError(f"{name} execution must return an object")
        return {"owner": name, **result}

    def execute_domains(self, task, assessments):
        results = []
        for assessment in assessments:
            if assessment["engineer"] in QA_ENGINEERS or assessment["status"] == "NO CHANGE REQUIRED":
                continue
            if assessment["status"] == "BLOCKED":
                results.append({"owner": assessment["engineer"], "status": "BLOCKED", "self_test_status": "NOT_RUN"})
                continue
            results.append(self.execute_one(assessment["engineer"], task))
        return results
