"""Evidence monitor for data submitted by Kilo Code through MCP; no host adapter."""
from __future__ import annotations

from Core.state import now
from Coordination.coordinator import DOMAIN_ENGINEERS, QA_ENGINEERS

REQUIRED_READINESS_CHECKS = (
    "mcp_server_connection", "mcp_tool_discovery", "mcp_tool_invocation",
    "agent_health", "engineer_registry", "engineer_activation",
    "qa_automation_tools", "qa_testing_tools", "project_structure",
    "project_read", "project_write", "terminal_process_execution",
)


class Monitor:
    """Validates externally observed evidence; never probes the host itself."""

    def health(self, agent_health: dict, mcp_health: dict) -> dict:
        agent_ok = isinstance(agent_health, dict) and agent_health.get("healthy") is True
        mcp_ok = isinstance(mcp_health, dict) and mcp_health.get("healthy") is True
        return {
            "healthy": agent_ok and mcp_ok,
            "checked_at": now(),
            "detail": {"agent": agent_health, "mcp": mcp_health},
        }

    def readiness(self, audit: dict) -> dict:
        if not isinstance(audit, dict) or not isinstance(audit.get("checks"), dict):
            return {"status": "FAIL", "failed_checks": ["invalid_readiness_audit_schema"], "checks": {}}
        checks = audit["checks"]
        required = list(REQUIRED_READINESS_CHECKS)
        if audit.get("gui_application_applicable") is True:
            required.append("gui_application_interaction")
        if audit.get("build_launch_applicable") is True:
            required.append("debug_release_build_launch")
        failed = []
        for name in required:
            item = checks.get(name)
            if not isinstance(item, dict) or str(item.get("status", "")).upper() != "PASS":
                failed.append(name)
                continue
            if not isinstance(item.get("evidence"), str) or not item["evidence"].strip():
                failed.append(name + ":evidence")
        activation = checks.get("engineer_activation", {})
        rows = activation.get("engineers", []) if isinstance(activation, dict) else []
        observed = {r.get("name"): r for r in rows if isinstance(r, dict) and isinstance(r.get("name"), str)}
        expected = DOMAIN_ENGINEERS + QA_ENGINEERS
        if set(observed) != set(expected):
            failed.append("engineer_activation_registry")
        else:
            for name in expected:
                row = observed[name]
                if str(row.get("status", "")).upper() not in {"PASS", "ACTIVE"}:
                    failed.append("engineer_activation:" + name)
                if not isinstance(row.get("evidence"), str) or not row["evidence"].strip():
                    failed.append("engineer_evidence:" + name)
        return {
            "status": "PASS" if not failed else "FAIL",
            "checked_at": now(),
            "checks": checks,
            "failed_checks": sorted(set(failed)),
        }

    def progress(self, task: dict) -> dict:
        return {
            "assessments": len(task.get("assessments", [])),
            "expected_domain_assessments": len(DOMAIN_ENGINEERS),
            "work_packages": len(task.get("work_packages", [])),
            "completed_packages": sum(p.get("status") == "DONE" for p in task.get("work_packages", [])),
            "qa_automation": any(r.get("engineer") == QA_ENGINEERS[0] for r in task.get("qa_results", [])),
            "qa_testing": any(r.get("engineer") == QA_ENGINEERS[1] for r in task.get("qa_results", [])),
            "phase": task.get("phase"),
        }
