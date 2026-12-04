"""Snapshot-based health checks; a host must call this module to monitor."""
from datetime import datetime, timezone, timedelta


def assess_sessions(sessions: list[dict], stale_after_seconds: int = 900) -> dict:
    now = datetime.now(timezone.utc)
    observations = []
    for session in sessions:
        state = session.get("observed_state", "UNKNOWN")
        heartbeat = session.get("last_observed_at")
        stale = None
        if heartbeat:
            try:
                stamp = datetime.fromisoformat(heartbeat.replace("Z", "+00:00"))
                if stamp.tzinfo is None:
                    stamp = stamp.replace(tzinfo=timezone.utc)
                stale = (now - stamp) > timedelta(seconds=max(1, stale_after_seconds))
            except (ValueError, TypeError, OverflowError):
                stale = True
        observations.append({
            "runtime_session_id": session.get("runtime_session_id"),
            "state": state,
            "stale": stale,
        })
    return {
        "observed_at": now.isoformat(),
        "session_count": len(sessions),
        "observations": observations,
        "limitations": [
            "This is a snapshot function, not a background monitoring daemon.",
            "Only provider-supplied timestamps and states are assessed.",
        ],
    }
