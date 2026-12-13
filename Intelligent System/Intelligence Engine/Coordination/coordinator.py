"""Pure workflow planner for the Intelligence Engine.

The Engine plans and schedules work. The connected Kilo Code MCP client executes
the returned work packages and reports fresh evidence through MCP tools. There
is deliberately no AgentAdapter/host-adapter layer and no pretend host execution.
"""
from __future__ import annotations

from typing import Any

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
ASSESSMENT_STATUSES = {"WORK REQUIRED", "NO CHANGE REQUIRED", "BLOCKED"}


class Coordinator:
    """Build evidence-checked assessments and bounded, dependency-aware batches.

    Methods return plans/instructions only. Kilo Code remains the host executor.
    """

    def __init__(self, max_parallel: int = 4):
        if not isinstance(max_parallel, int) or max_parallel < 1:
            raise ValueError("max_parallel must be a positive integer")
        self.max_parallel = max_parallel

    @staticmethod
    def validate_assessments(assessments: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if not isinstance(assessments, list):
            raise TypeError("assessments must be a list")
        by_name: dict[str, dict[str, Any]] = {}
        for row in assessments:
            if not isinstance(row, dict):
                raise TypeError("Each Engineer assessment must be an object")
            name = row.get("engineer")
            if name not in DOMAIN_ENGINEERS:
                raise ValueError(f"Unexpected Domain Engineer assessment: {name!r}")
            if name in by_name:
                raise ValueError(f"Duplicate assessment for {name}")
            status = str(row.get("status", "")).upper().replace("_", " ")
            if status not in ASSESSMENT_STATUSES:
                raise ValueError(f"Invalid assessment status from {name}: {status}")
            evidence = row.get("evidence")
            rationale = row.get("rationale") or row.get("reason")
            if not isinstance(evidence, str) or not evidence.strip():
                raise ValueError(f"{name} assessment requires fresh evidence")
            if not isinstance(rationale, str) or not rationale.strip():
                raise ValueError(f"{name} assessment requires a rationale")
            by_name[name] = {**row, "status": status, "evidence": evidence.strip(),
                             "rationale": rationale.strip()}
        missing = [name for name in DOMAIN_ENGINEERS if name not in by_name]
        if missing:
            raise ValueError("Missing mandatory Domain Engineer assessments: " + ", ".join(missing))
        return [by_name[name] for name in DOMAIN_ENGINEERS]

    def build_work_packages(self, assessments: list[dict[str, Any]]) -> list[dict[str, Any]]:
        validated = self.validate_assessments(assessments)
        packages = []
        for row in validated:
            if row["status"] != "WORK REQUIRED":
                continue
            name = row["engineer"]
            dependencies = row.get("dependencies", [])
            resources = row.get("resources") or row.get("files") or row.get("components") or []
            if not isinstance(dependencies, list) or not all(isinstance(x, str) for x in dependencies):
                raise ValueError(f"{name}: dependencies must be a list of package IDs")
            if not isinstance(resources, list) or not all(isinstance(x, str) for x in resources):
                raise ValueError(f"{name}: resources/files/components must be a list of strings")
            packages.append({
                "package_id": row.get("package_id") or name,
                "owner": name,
                "status": "PENDING",
                "scope": row.get("scope") or row["rationale"],
                "acceptance_criteria": row.get("acceptance_criteria", []),
                "dependencies": list(dict.fromkeys(dependencies)),
                "resources": sorted(set(resources)),
                "integration_notes": row.get("integration_notes", ""),
                "assessment_evidence": row["evidence"],
            })
        ids = {p["package_id"] for p in packages}
        if len(ids) != len(packages):
            raise ValueError("Work package IDs must be unique")
        for package in packages:
            unknown = set(package["dependencies"]) - ids
            if unknown:
                raise ValueError(f"{package['package_id']} has unknown dependencies: {sorted(unknown)}")
            if package["package_id"] in package["dependencies"]:
                raise ValueError(f"{package['package_id']} cannot depend on itself")
        return packages

    def next_execution_batch(
        self,
        packages: list[dict[str, Any]],
        completed: set[str] | list[str] | None = None,
        running: set[str] | list[str] | None = None,
    ) -> list[dict[str, Any]]:
        """Return a safe batch for Kilo Code to dispatch concurrently.

        Packages sharing a declared resource are serialized. Dependencies must
        be completed. This method never starts host processes or claims execution.
        """
        completed_ids = set(completed or [])
        running_ids = set(running or [])
        package_ids = {p["package_id"] for p in packages}
        if len(package_ids) != len(packages):
            raise ValueError("Work package IDs must be unique")
        for package in packages:
            unknown = set(package.get("dependencies", [])) - package_ids
            if unknown:
                raise ValueError(f"{package['package_id']} has unknown dependencies: {sorted(unknown)}")
        ready = [
            p for p in packages
            if p.get("status", "PENDING") == "PENDING"
            and p["package_id"] not in completed_ids | running_ids
            and set(p.get("dependencies", [])) <= completed_ids
        ]
        batch: list[dict[str, Any]] = []
        locked_resources: set[str] = set()
        for package in ready:
            resources = set(package.get("resources", []))
            if resources & locked_resources:
                continue
            batch.append(package)
            locked_resources.update(resources)
            if len(batch) >= self.max_parallel:
                break
        return batch

    @staticmethod
    def qa_sequence() -> list[str]:
        return list(QA_ENGINEERS)
