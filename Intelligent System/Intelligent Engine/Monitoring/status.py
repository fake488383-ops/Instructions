"""Structured task monitoring helpers."""


def update_status(result, status):
    result.status = status
    result.events.append({"type": "STATUS_CHANGED", "status": status.value})


def record_metric(result, name, value, unit=None):
    if not name:
        raise ValueError("Metric name is required.")
    event = {"type": "METRIC", "name": str(name), "value": value}
    if unit:
        event["unit"] = str(unit)
    result.events.append(event)
    return event


def summarize(result):
    statuses = [event.get("status") for event in result.events if event.get("type") == "STATUS_CHANGED"]
    return {
        "task_id": result.task_id,
        "current_status": result.status.value,
        "status_transitions": statuses,
        "event_count": len(result.events),
        "execution_count": len(result.execution),
        "qa_count": len(result.qa),
        "blocker_count": len(result.blockers),
    }
