"""Event-driven health snapshots from explicit server/host observations."""
from typing import Any

def summarize_events(events: list[dict[str, Any]]) -> dict[str, Any]:
    latest = events[-1] if events else None
    return {"status": "OBSERVATIONS_RECEIVED" if events else "NOT VERIFIED",
            "event_count": len(events), "latest_event": latest,
            "monitoring_mode": "EXPLICIT_EVENT_DRIVEN",
            "continuous_background_monitoring": False,
            "note": "No event means no visibility; absence of events is not proof of agent inactivity or health."}
