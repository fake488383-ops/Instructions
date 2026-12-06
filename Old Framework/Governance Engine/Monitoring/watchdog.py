"""Task-scoped continuous polling watchdog for real provider sessions."""
from __future__ import annotations

import threading
from datetime import datetime, timezone
from typing import Any, Callable


_FAILURE_STATES = {"FAILED", "ERROR", "CANCELLED", "TIMED_OUT"}
_TERMINAL_STATES = _FAILURE_STATES | {"COMPLETED", "SUCCEEDED", "SUCCESS"}


def _parse_time(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


class ContinuousWatchdog:
    """Poll authentic session IDs, record evidence and emit each incident once."""

    def __init__(
        self,
        run: dict[str, Any],
        adapter: Any,
        *,
        poll_interval_seconds: float = 15,
        stale_after_seconds: int = 900,
        on_incident: Callable[[dict[str, Any]], None] | None = None,
    ):
        self.run = run
        self.adapter = adapter
        self.interval = max(1.0, min(float(poll_interval_seconds), 300.0))
        self.stale_after = max(30, min(int(stale_after_seconds), 86400))
        self.on_incident = on_incident
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._incident_keys: set[str] = set()
        self._lock = threading.RLock()
        self.last_error: str | None = None

    @property
    def is_running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self) -> "ContinuousWatchdog":
        with self._lock:
            if self.is_running:
                return self
            self._stop.clear()
            self._thread = threading.Thread(
                target=self._loop, name=f"governance-watchdog-{self.run.get('run_id', 'run')}",
                daemon=True,
            )
            self._thread.start()
            self.run["watchdog"] = {
                "status": "RUNNING",
                "started_at": datetime.now(timezone.utc).isoformat(),
                "poll_interval_seconds": self.interval,
                "stale_after_seconds": self.stale_after,
            }
            return self

    def stop(self, timeout_seconds: float = 5.0) -> bool:
        self._stop.set()
        thread = self._thread
        if thread is not None:
            thread.join(max(0.1, min(float(timeout_seconds), 30.0)))
        stopped = thread is None or not thread.is_alive()
        self.run.setdefault("watchdog", {})["status"] = "STOPPED" if stopped else "STOP_TIMEOUT"
        self.run["watchdog"]["stopped_at"] = datetime.now(timezone.utc).isoformat()
        return stopped

    def _emit(self, incident: dict[str, Any]) -> None:
        key = f"{incident.get('runtime_session_id')}:{incident.get('kind')}"
        if key in self._incident_keys:
            return
        self._incident_keys.add(key)
        self.run.setdefault("watchdog_events", []).append(incident)
        if self.on_incident is not None:
            try:
                self.on_incident(incident)
            except Exception as exc:
                self.last_error = f"{type(exc).__name__}: {exc}"

    def _poll_session(self, session: dict[str, Any]) -> None:
        session_id = session.get("runtime_session_id")
        if not isinstance(session_id, str) or not session_id.strip():
            return
        try:
            observed = self.adapter.retrieve_session_status(session_id)
            if not isinstance(observed, dict):
                raise RuntimeError("Provider returned a non-object session status")
            state = str(observed.get("state", observed.get("status", "UNKNOWN"))).upper()
            now = datetime.now(timezone.utc).isoformat()
            session["watchdog_last_observed_at"] = now
            session["watchdog_observed_state"] = state
            session["watchdog_status_evidence"] = observed
            if state in _FAILURE_STATES:
                self._emit({
                    "kind": "SESSION_FAILURE", "runtime_session_id": session_id,
                    "role_id": session.get("role_id"), "state": state,
                    "observed_at": now, "provider_evidence": observed,
                })
                return
            if state in _TERMINAL_STATES:
                return
            progress_value = next(
                (observed.get(key) for key in
                 ("last_progress_at", "last_heartbeat_at", "updated_at", "last_activity_at")
                 if observed.get(key)),
                None,
            )
            progress_time = _parse_time(progress_value)
            if progress_time is None:
                session["watchdog_progress_signal"] = "UNAVAILABLE"
                return
            age = (datetime.now(timezone.utc) - progress_time.astimezone(timezone.utc)).total_seconds()
            session["watchdog_progress_signal"] = "PROVIDER_TIMESTAMP"
            if age > self.stale_after:
                self._emit({
                    "kind": "STALE_SESSION", "runtime_session_id": session_id,
                    "role_id": session.get("role_id"), "state": state,
                    "progress_timestamp": progress_value, "age_seconds": int(age),
                    "observed_at": now, "provider_evidence": observed,
                })
        except Exception as exc:
            self.last_error = f"{type(exc).__name__}: {exc}"
            self._emit({
                "kind": "MONITORING_ERROR", "runtime_session_id": session_id,
                "role_id": session.get("role_id"),
                "error": self.last_error,
                "observed_at": datetime.now(timezone.utc).isoformat(),
            })

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                for session in list(self.run.get("engineer_sessions", [])):
                    if self._stop.is_set():
                        break
                    if isinstance(session, dict):
                        self._poll_session(session)
            except Exception as exc:
                self.last_error = f"{type(exc).__name__}: {exc}"
                self.run.setdefault("watchdog_events", []).append({
                    "kind": "WATCHDOG_LOOP_ERROR", "error": self.last_error,
                    "observed_at": datetime.now(timezone.utc).isoformat(),
                })
            self._stop.wait(self.interval)
