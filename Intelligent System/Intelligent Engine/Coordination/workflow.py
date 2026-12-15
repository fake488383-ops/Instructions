from concurrent.futures import ThreadPoolExecutor

from ..models import ENGINEER_ROLES, WorkItem


ACTION_OUTCOMES = {"ACTION", "IMPLEMENT", "CHANGE_REQUIRED"}
ASSESSMENT_OUTCOMES = ACTION_OUTCOMES | {"NO_CHANGE", "BLOCKED"}


def collect_assessments(gateway, task):
    """Assess every canonical Engineer concurrently and retain canonical order."""
    assess_method = getattr(gateway, "assess", None)
    if not callable(assess_method):
        raise TypeError("AgentGateway must implement assess(role, task).")

    def assess(role):
        item = assess_method(role, task)
        if item is None or getattr(item, "role", None) != role:
            raise ValueError("Missing or mismatched assessment: " + role)
        outcome = str(getattr(item, "outcome", "")).upper()
        summary = getattr(item, "summary", "")
        if outcome not in ASSESSMENT_OUTCOMES or not isinstance(summary, str) or not summary.strip():
            raise ValueError("Missing or invalid assessment: " + role)
        if outcome in ACTION_OUTCOMES and not isinstance(getattr(item, "actions", None), list):
            raise ValueError("Assessment actions must be a list: " + role)
        return item

    with ThreadPoolExecutor(
        max_workers=len(ENGINEER_ROLES),
        thread_name_prefix="engineer-assess",
    ) as pool:
        results = list(pool.map(assess, ENGINEER_ROLES))

    if len(results) != len(ENGINEER_ROLES):
        raise ValueError("The complete canonical Engineer assessment set is required.")
    return results


def build_plan(assessments):
    """Create uniquely identified work items and resolve role-level dependencies."""
    seen_roles = set()
    raw_items = []
    role_items = {}

    for assessment in assessments:
        role = getattr(assessment, "role", None)
        if role not in ENGINEER_ROLES or role in seen_roles:
            raise ValueError("Unknown or duplicate Engineer assessment: " + str(role))
        seen_roles.add(role)

        outcome = str(getattr(assessment, "outcome", "")).upper()
        if outcome not in ASSESSMENT_OUTCOMES:
            raise ValueError("Unsupported assessment outcome for " + role)

        actions = getattr(assessment, "actions", [])
        if outcome in ACTION_OUTCOMES and not actions:
            raise ValueError("Engineer requested action but supplied no work items: " + role)
        if outcome not in ACTION_OUTCOMES:
            continue
        if not isinstance(actions, list):
            raise ValueError("Assessment actions must be a list: " + role)

        for index, action in enumerate(actions, 1):
            if not isinstance(action, dict):
                raise TypeError("Each action must be a structured object: " + role)
            description = action.get("description")
            if not isinstance(description, str) or not description.strip():
                raise ValueError("Every work item requires a description: " + role)

            item_id = str(action.get("item_id") or f"{role}:{index}").strip()
            if not item_id:
                raise ValueError("Work item ID must not be empty.")
            dependencies = action.get("depends_on", getattr(assessment, "dependencies", [])) or []
            if not isinstance(dependencies, (list, tuple, set)):
                raise TypeError("Work item dependencies must be a list: " + item_id)
            criteria = action.get("acceptance_criteria", [])
            if not isinstance(criteria, list):
                raise TypeError("Acceptance criteria must be a list: " + item_id)

            raw_items.append({
                "item_id": item_id,
                "owner": role,
                "description": description.strip(),
                "depends_on": list(dependencies),
                "acceptance_criteria": list(criteria),
            })
            role_items.setdefault(role, []).append(item_id)

    if seen_roles != set(ENGINEER_ROLES):
        missing = [role for role in ENGINEER_ROLES if role not in seen_roles]
        raise ValueError("Incomplete Engineer assessment set: " + ", ".join(missing))

    all_ids = [item["item_id"] for item in raw_items]
    if len(all_ids) != len(set(all_ids)):
        raise ValueError("Duplicate work item IDs are not allowed.")

    plan = []
    for raw in raw_items:
        resolved = []
        for dependency in raw["depends_on"]:
            token = str(dependency).strip()
            if token in role_items:
                resolved.extend(role_items[token])
            else:
                resolved.append(token)
        if raw["item_id"] in resolved:
            raise ValueError("A work item cannot depend on itself: " + raw["item_id"])
        plan.append(WorkItem(
            raw["item_id"],
            raw["owner"],
            raw["description"],
            list(dict.fromkeys(resolved)),
            raw["acceptance_criteria"],
        ))
    return plan


def execution_waves(items):
    """Group independent work into concurrent waves, respecting item dependencies."""
    pending = {}
    for item in items:
        if not isinstance(item.item_id, str) or not item.item_id.strip():
            raise ValueError("Every work item requires a non-empty ID.")
        if item.item_id in pending:
            raise ValueError("Duplicate work item ID: " + item.item_id)
        pending[item.item_id] = item

    known = set(pending)
    completed = set()
    waves = []
    for item in items:
        unknown = set(item.depends_on or []) - known
        if unknown:
            raise ValueError(
                "Unknown dependencies for " + item.item_id + ": " + ", ".join(sorted(unknown))
            )

    while pending:
        ready = [
            item for item in pending.values()
            if set(item.depends_on or []) <= completed
        ]
        if not ready:
            raise ValueError("Dependency cycle detected in Engineer work plan.")
        waves.append(ready)
        for item in ready:
            completed.add(item.item_id)
            pending.pop(item.item_id)
    return waves
