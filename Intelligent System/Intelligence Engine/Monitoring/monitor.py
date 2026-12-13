from __future__ import annotations

from Core.state import now
from Coordination.coordinator import ENGINEER_ORDER

REQUIRED_READINESS_CHECKS = (
    "mcp_server_connection",
    "mcp_tool_discovery",
    "mcp_tool_invocation",
    "agent_health",
    "engineer_registry",
    "engineer_activation",
    "qa_automation_tools",
    "qa_testing_tools",
    "project_structure",
    "project_read",
    "project_write",
    "terminal_process_execution",
)


class Monitor:
    """Evidence-based health, readiness and task-progress monitor."""

    def __init__(self, agent):
        self.agent = agent

    def health(self):
        try:
            agent_result = self.agent.health()
            agent_healthy = isinstance(agent_result, dict) and agent_result.get("healthy") is True
            mcp_probe = getattr(self.agent, "mcp_health", None)
            if not callable(mcp_probe):
                return {
                    "healthy": False,
                    "checked_at": now(),
                    "detail": {
                        "agent": agent_result,
                        "mcp": "mcp_health() adapter probe is required",
                    },
                }
            mcp_result = mcp_probe()
            mcp_healthy = isinstance(mcp_result, dict) and mcp_result.get("healthy") is True
            return {
                "healthy": agent_healthy and mcp_healthy,
                "checked_at": now(),
                "detail": {"agent": agent_result, "mcp": mcp_result},
            }
        except Exception as exc:
            return {
                "healthy": False,
                "checked_at": now(),
                "detail": f"{type(exc).__name__}: {exc}",
            }

    def readiness(self):
        """Call a real host audit and reject missing, stale-shaped or simulated checks."""
        health = self.health()
        health_detail = health.get("detail", {})
        agent_detail = health_detail.get("agent", {}) if isinstance(health_detail, dict) else {}
        mcp_detail = health_detail.get("mcp", {}) if isinstance(health_detail, dict) else {}
        agent_healthy = isinstance(agent_detail, dict) and agent_detail.get("healthy") is True
        mcp_healthy = isinstance(mcp_detail, dict) and mcp_detail.get("healthy") is True
        if not agent_healthy:
            return {
                "status": "BLOCKED",
                "checked_at": now(),
                "checks": {},
                "failed_checks": ["agent_health"],
                "reason": "Connected AI Agent is unavailable; readiness repair requires the Agent or another independent host recovery channel.",
            }
        if not mcp_healthy:
            return {
                "status": "FAIL",
                "checked_at": now(),
                "checks": {},
                "failed_checks": ["mcp_server_connection"],
                "reason": "MCP health probe failed while the Agent remains available; use the independent host repair channel, then re-probe.",
            }
        audit_method = getattr(self.agent, "readiness_audit", None)
        if not callable(audit_method):
            return {
                "status": "BLOCKED",
                "checked_at": now(),
                "checks": {},
                "failed_checks": ["readiness_audit_adapter_missing"],
                "reason": "The connected host adapter does not implement readiness_audit().",
            }
        try:
            audit = audit_method()
        except Exception as exc:
            return {
                "status": "BLOCKED",
                "checked_at": now(),
                "checks": {},
                "failed_checks": ["readiness_audit"],
                "reason": f"{type(exc).__name__}: {exc}",
            }
        if not isinstance(audit, dict) or not isinstance(audit.get("checks"), dict):
            return {
                "status": "FAIL",
                "checked_at": now(),
                "checks": {},
                "failed_checks": ["invalid_readiness_audit_schema"],
                "reason": "readiness_audit() must return an object containing a checks object.",
            }

        checks = audit["checks"]
        required = list(REQUIRED_READINESS_CHECKS)
        for optional_name, applicability_name in (
            ("gui_application_interaction", "gui_application_applicable"),
            ("debug_release_build_launch", "build_launch_applicable"),
        ):
            if audit.get(applicability_name) is True:
                required.append(optional_name)

        failed = []
        for name in required:
            item = checks.get(name)
            if not isinstance(item, dict):
                failed.append(name)
                continue
            status = str(item.get("status", "")).upper()
            evidence = item.get("evidence")
            if status != "PASS" or not isinstance(evidence, str) or not evidence.strip():
                failed.append(name)

        engineer_check = checks.get("engineer_activation", {})
        engineer_rows = engineer_check.get("engineers", []) if isinstance(engineer_check, dict) else []
        observed = {
            row.get("name"): row
            for row in engineer_rows
            if isinstance(row, dict) and isinstance(row.get("name"), str)
        }
        if set(observed) != set(ENGINEER_ORDER):
            failed.append("engineer_activation_registry")
        else:
            for name in ENGINEER_ORDER:
                row = observed[name]
                if str(row.get("status", "")).upper() not in {"PASS", "ACTIVE"}:
                    failed.append(f"engineer_activation:{name}")
                if not isinstance(row.get("evidence"), str) or not row["evidence"].strip():
                    failed.append(f"engineer_evidence:{name}")

        # An optional check is valid only when the adapter explicitly marks it not applicable.
        for name, applicability_name in (
            ("gui_application_interaction", "gui_application_applicable"),
            ("debug_release_build_launch", "build_launch_applicable"),
        ):
            if audit.get(applicability_name) is False:
                item = checks.get(name)
                if isinstance(item, dict) and str(item.get("status", "")).upper() not in {"NOT_APPLICABLE", "PASS"}:
                    failed.append(name)

        return {
            "status": "PASS" if not failed else "FAIL",
            "checked_at": now(),
            "checks": checks,
            "failed_checks": sorted(set(failed)),
            "applicability": {
                "gui_application_interaction": audit.get("gui_application_applicable"),
                "debug_release_build_launch": audit.get("build_launch_applicable"),
            },
            "host": audit.get("host", {}),
        }

    def progress(self, task):
        return {
            "assessments": len(task.get("assessments", [])),
            "expected": len(ENGINEER_ORDER),
            "domain_results": len(task.get("domain_results", [])),
            "qa_automation": bool(task.get("qa_automation")),
            "qa_testing": bool(task.get("qa_testing")),
            "correction_rounds": len(task.get("corrections", [])),
            "phase": task.get("phase"),
        }
