from concurrent.futures import ThreadPoolExecutor
from ..models import ENGINEER_ROLES, WorkItem


def collect_assessments(gateway, task):
    """Activate all canonical Engineers concurrently; preserve canonical result order."""
    def assess(role):
        item = gateway.assess(role, task)
        if (
            item.role != role
            or item.outcome.upper() not in {"ACTION", "IMPLEMENT", "CHANGE_REQUIRED", "NO_CHANGE", "BLOCKED"}
            or not item.summary.strip()
        ):
            raise ValueError("Missing or invalid assessment: " + role)
        return item

    with ThreadPoolExecutor(max_workers=len(ENGINEER_ROLES), thread_name_prefix="engineer-assess") as pool:
        return list(pool.map(assess, ENGINEER_ROLES))


def build_plan(assessments):
    return [
        WorkItem(
            f"{assessment.role}:{index}",
            assessment.role,
            str(action["description"]),
            list(action.get("depends_on", assessment.dependencies)),
            list(action.get("acceptance_criteria", [])),
        )
        for assessment in assessments
        if assessment.outcome.upper() in {"ACTION", "IMPLEMENT", "CHANGE_REQUIRED"}
        for index, action in enumerate(assessment.actions, 1)
        if str(action.get("description", "")).strip()
    ]


def execution_waves(items):
    """Group independent work into concurrent waves, respecting dependencies."""
    pending = {item.item_id: item for item in items}
    known = set(pending)
    completed = set()
    waves = []
    if any(set(item.depends_on) - known for item in items):
        raise ValueError("Unknown dependency.")
    while pending:
        ready = [item for item in pending.values() if set(item.depends_on) <= completed]
        if not ready:
            raise ValueError("Dependency cycle.")
        waves.append(ready)
        for item in ready:
            completed.add(item.item_id)
            pending.pop(item.item_id)
    return waves
