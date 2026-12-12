"""Explicit host-event monitor. It cannot observe an agent unless the host reports events."""
from collections import deque
from datetime import datetime, timezone
from threading import RLock
from typing import Any

class AgentEventMonitor:
    def __init__(self, max_events: int = 1000):
        self._events = deque(maxlen=max(10, min(int(max_events), 10000)))
        self._lock = RLock()
    def record(self, task_id: str, event_type: str, detail: str, source: str = "connected_agent_host") -> dict[str, Any]:
        if not task_id.strip() or not event_type.strip() or not detail.strip():
            raise ValueError("task_id, event_type and detail are required")
        item = {"task_id": task_id, "event_type": event_type, "detail": detail,
                "source": source, "timestamp": datetime.now(timezone.utc).isoformat()}
        with self._lock: self._events.append(item)
        return {"recorded": True, "event": item}
    def list_for_task(self, task_id: str, limit: int = 100) -> dict[str, Any]:
        with self._lock: items = [x for x in self._events if x["task_id"] == task_id]
        return {"task_id": task_id, "events": items[-max(1, min(int(limit), 500)):],
                "monitoring_mode": "EXPLICIT_HOST_REPORTED_EVENTS_ONLY",
                "background_visibility": False}
