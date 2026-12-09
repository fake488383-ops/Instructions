"""Task and handoff coordination helpers; execution remains with the connected agent."""
from typing import Any

def create_handoff(task_id: str, from_role: str, to_role: str, summary: str, evidence: list[str] | None = None) -> dict[str, Any]:
    if not all(x.strip() for x in (task_id, from_role, to_role, summary)):
        raise ValueError("Task, roles and handoff summary are required")
    return {"task_id": task_id, "from_role": from_role, "to_role": to_role,
            "summary": summary, "evidence": evidence or [], "execution_owner": "CONNECTED_AI_AGENT",
            "status": "HANDOFF_RECORDED_NOT_EXECUTED"}
