"""Sequential orchestration for the 14 copied Development Engineer roles.

The orchestrator creates an ordered work plan. The connected host AI Agent still
performs the work using its own tools or verified native subagents.
"""
from __future__ import annotations

from typing import Any

from planner import build_development_plan

MANDATORY_OPENING_ROLE = "Architecture Engineer"
MANDATORY_QA_ORDER = ("QA Testing Engineer", "QA Automation Engineer")


def build_orchestration_plan(
    task_description: str,
    roles: list[dict[str, Any]],
    *,
    requires_build: bool = False,
    requires_runtime: bool = False,
) -> dict[str, Any]:
    """Select relevant domain Engineers and append both QA roles in strict order."""
    plan = build_development_plan(
        task_description,
        roles,
        requires_build=requires_build,
        requires_runtime=requires_runtime,
    )
    if plan.get("status") == "FAIL":
        return plan

    by_name = {str(role.get("name", role.get("folder_name", ""))): role for role in roles}
    relevant = [
        item["engineer"]
        for item in plan.get("ranked_engineers", [])
        if item["engineer"] not in {MANDATORY_OPENING_ROLE, *MANDATORY_QA_ORDER}
    ]
    ordered: list[str] = []
    for name in (MANDATORY_OPENING_ROLE, *relevant, *MANDATORY_QA_ORDER):
        if name in by_name and name not in ordered:
            ordered.append(name)

    packets_by_name = {
        packet["engineer"]: packet
        for packet in plan.get("work_packets", [])
    }
    packets = []
    for index, name in enumerate(ordered, start=1):
        packet = dict(packets_by_name.get(name, {}))
        if not packet:
            packet = {
                "engineer": name,
                "objective": f"Perform the {name} stage required by the coordinated task lifecycle.",
                "inputs": ["task description", "previous Engineer handoffs", "full Engineer charter"],
                "required_outputs": ["work result", "self-check result", "evidence reference"],
            }
        packet.update({
            "sequence": index,
            "depends_on": ordered[index - 2] if index > 1 else None,
            "execution_policy": "Complete and record this handoff before starting the next Engineer stage.",
        })
        if name == "QA Testing Engineer":
            packet["stage"] = "independent_manual_product_verification"
        elif name == "QA Automation Engineer":
            packet["stage"] = "automated_regression_and_test_report"
        elif name == MANDATORY_OPENING_ROLE:
            packet["stage"] = "project_discovery_and_architecture_review"
        else:
            packet["stage"] = "domain_implementation_or_review"
        packets.append(packet)

    plan.update({
        "status": "READY_FOR_AGENT_REVIEW" if plan.get("ranked_engineers") else "NEEDS_AGENT_REVIEW",
        "orchestration": "SEQUENTIAL_ENGINEER_HANDOFFS",
        "assessed_engineer_count": len(roles),
        "selected_engineers": ordered,
        "execution_order": ordered,
        "work_packets": packets,
        "qa_sequence": list(MANDATORY_QA_ORDER),
        "final_test_report_owner": "QA Automation Engineer",
        "final_approval_owner": "Governance Engine",
        "dispatch_boundary": (
            "The MCP Server prepares and tracks this sequence. The connected host Agent "
            "must execute each packet and use native subagents only when verified."
        ),
        "limitations": list(plan.get("limitations", [])) + [
            "Sequential ordering is a coordination contract, not proof that independent AI sessions were spawned.",
            "Both QA roles are included in every prepared task; their checks must use actual project evidence.",
        ],
    })
    return plan
