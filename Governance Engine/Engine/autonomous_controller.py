"""Autonomous Governance Engine runtime controller.

Performs real adapter discovery/handshakes, independent-session smoke checks,
and the mandatory serial assessment of all 35 canonical Engineer roles.
It never simulates sessions or reports connectivity from manifest/CLI presence.
Python 3.10+, standard library only.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

GOVERNANCE_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = GOVERNANCE_ROOT.parent
if str(GOVERNANCE_ROOT) not in sys.path:
    sys.path.insert(0, str(GOVERNANCE_ROOT))

from Agent.adapter_factory import AdapterFactory, AdapterFactoryError  # noqa: E402

TERMINAL_STATES = {"COMPLETED", "FAILED", "CANCELLED", "ERROR"}
SUCCESS_STATES = {"COMPLETED", "SUCCEEDED", "SUCCESS"}
MAX_ADAPTERS = 10


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load_roles(engineers_root: Path) -> list[dict[str, Any]]:
    roles: list[dict[str, Any]] = []
    for folder in sorted(engineers_root.iterdir()):
        if not folder.is_dir() or not (folder / "ENGINEER.md").is_file():
            continue
        profile_path = folder / "CAPABILITY_PROFILE.json"
        if not profile_path.is_file():
            raise RuntimeError(f"{folder.name}: CAPABILITY_PROFILE.json missing")
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
        if profile.get("engineer") != folder.name:
            raise RuntimeError(f"{folder.name}: profile identity mismatch")
        charter = (folder / "ENGINEER.md").read_text(encoding="utf-8")
        roles.append({
            "role_id": folder.name,
            "profile": profile,
            "charter": charter,
        })
    if len(roles) != 35:
        raise RuntimeError(f"Expected exactly 35 canonical Engineers; found {len(roles)}")
    return roles


class AutonomousGovernanceController:
    """Fail-closed controller; all provider actions go through real host adapters."""

    def __init__(self, workspace_root: str | Path = PROJECT_ROOT, *,
                 timeout_seconds: int = 300, poll_interval_seconds: float = 2.0):
        self.root = Path(workspace_root).expanduser().resolve()
        self.timeout_seconds = max(5, min(int(timeout_seconds), 1800))
        self.poll_interval_seconds = max(0.2, min(float(poll_interval_seconds), 10.0))
        self.factory = AdapterFactory(self.root)

    def discover_and_connect(self) -> dict[str, Any]:
        discovered = self.factory.discover()[:MAX_ADAPTERS]
        attempts: list[dict[str, Any]] = []
        connected: list[tuple[str, Any]] = []
        for item in discovered:
            provider_id = item["provider_id"]
            try:
                adapter = self.factory.load(provider_id)
                handshake = self.factory.connect(adapter)
            except Exception as exc:
                handshake = {"status": "FAILED", "connected": False,
                             "reason": f"{type(exc).__name__}: {exc}"}
                adapter = None
            attempts.append({"provider_id": provider_id, **handshake})
            if adapter is not None and handshake.get("connected") is True:
                connected.append((provider_id, adapter))
        return {
            "discovered_adapter_count": len(discovered),
            "connection_attempts": attempts,
            "connected_providers": [provider for provider, _ in connected],
            "status": "CONNECTED" if connected else (
                "BLOCKED" if not discovered else "NOT VERIFIED"
            ),
            "_connected": connected,
        }

    def _wait_for_result(self, adapter: Any, session_id: str) -> dict[str, Any]:
        deadline = time.monotonic() + self.timeout_seconds
        last_status: dict[str, Any] = {}
        while time.monotonic() < deadline:
            value = adapter.retrieve_session_status(session_id)
            if not isinstance(value, dict):
                raise RuntimeError("Provider returned invalid session status")
            last_status = value
            state = str(value.get("state", value.get("status", ""))).upper()
            if state in TERMINAL_STATES or state in SUCCESS_STATES:
                break
            time.sleep(self.poll_interval_seconds)
        else:
            return {"status": "TIMEOUT", "session_status": last_status,
                    "output_retrieved": False}
        state = str(last_status.get("state", last_status.get("status", ""))).upper()
        if state not in SUCCESS_STATES:
            return {"status": state or "NOT VERIFIED", "session_status": last_status,
                    "output_retrieved": False}
        output = adapter.retrieve_session_output(session_id)
        if not isinstance(output, (dict, str)) or not output:
            raise RuntimeError("Provider returned no retrievable session output")
        if isinstance(output, dict):
            has_payload = any(value not in (None, "", [], {}) for key, value in output.items()
                              if key not in {"metadata", "timestamps"})
        else:
            has_payload = bool(output.strip())
        if not has_payload:
            raise RuntimeError("Provider session output is empty")
        return {"status": "COMPLETED", "session_status": last_status,
                "output_retrieved": True, "output": output}

    def _dispatch_probe(self, adapter: Any, role_id: str, probe_id: str) -> dict[str, Any]:
        packet = {
            "work_item_id": probe_id,
            "task": "Governance Engine connectivity smoke test",
            "objective": (
                "Read-only probe: confirm this is an independent Engineer session, "
                "read the supplied role context, return a short structured response, "
                "and do not modify files, run builds, install tools, or create folders."
            ),
            "read_only": True,
            "allow_file_changes": False,
            "required_output": ["probe_id", "role_id", "runtime_session_id", "result"],
        }
        dispatched = self.factory.dispatch(adapter, role_id, packet)
        session_id = dispatched["runtime_session_id"]
        observed = self._wait_for_result(adapter, session_id)
        return {
            "role_id": role_id, "work_item_id": probe_id,
            "runtime_session_id": session_id,
            "dispatch_state": dispatched.get("dispatch_state", "ACCEPTED"),
            **observed,
        }

    def self_check(self) -> dict[str, Any]:
        connection = self.discover_and_connect()
        providers = connection.pop("_connected")
        result: dict[str, Any] = {
            "checked_at": _now(),
            "workspace_root": str(self.root),
            "connection": connection,
            "smoke_test": {"status": "NOT RUN", "sessions": []},
            "overall_status": "BLOCKED",
            "limitations": [],
        }
        if not providers:
            result["limitations"].append(
                "No provider adapter completed a real runtime handshake. "
                "Install/configure the active host adapter; CLI presence or a manifest is not connectivity."
            )
            return result

        # Do not switch providers after a dispatch may have been accepted: that could
        # create duplicate live work. Try another provider only before dispatch starts.
        for provider_id, adapter in providers:
            sessions: list[dict[str, Any]] = []
            try:
                sessions.append(self._dispatch_probe(
                    adapter, "QA Automation Engineer", f"governance-probe-{provider_id}-a"
                ))
                sessions.append(self._dispatch_probe(
                    adapter, "QA Testing Engineer", f"governance-probe-{provider_id}-b"
                ))
                ids = [item["runtime_session_id"] for item in sessions]
                passed = (
                    len(ids) == 2 and len(set(ids)) == 2
                    and all(item["status"] == "COMPLETED"
                            and item["output_retrieved"] for item in sessions)
                )
                result["smoke_test"] = {
                    "provider_id": provider_id,
                    "status": "PASS" if passed else "FAIL",
                    "independent_sessions": len(set(ids)),
                    "sessions": sessions,
                }
                result["overall_status"] = "PASS" if passed else "NOT VERIFIED"
                if not passed:
                    result["limitations"].append(
                        "Provider handshake succeeded, but two distinct completed sessions "
                        "with retrievable outputs were not verified."
                    )
                return result
            except Exception as exc:
                result["smoke_test"] = {
                    "provider_id": provider_id, "status": "FAIL", "sessions": sessions,
                    "error": f"{type(exc).__name__}: {exc}",
                }
                result["limitations"].append(
                    "Smoke dispatch/result collection failed. No alternate provider was "
                    "started because a dispatch may already be live; reconcile its session first."
                )
                return result
        return result

    def assess_all_engineers(self, task: dict[str, Any]) -> dict[str, Any]:
        """Dispatch a real, read-only assessment session to each Engineer serially."""
        if not isinstance(task, dict) or not task:
            raise ValueError("A non-empty task object is required")
        roles = _load_roles(self.root / "Engineering Team")
        connection = self.discover_and_connect()
        providers = connection.pop("_connected")
        report: dict[str, Any] = {
            "started_at": _now(), "task": task,
            "assessment_mode": "SERIAL_READ_ONLY_ALL_35",
            "expected_engineers": 35, "dispatched": 0, "completed": 0,
            "sessions": [], "provider_attempts": connection["connection_attempts"],
            "status": "BLOCKED", "limitations": [],
        }
        if not providers:
            report["limitations"].append("No verified live provider adapter is connected.")
            report["finished_at"] = _now()
            return report

        # Use the first verified provider. Never duplicate an uncertain dispatch by
        # silently switching adapters after a session ID has been returned.
        provider_id, adapter = providers[0]
        report["provider_id"] = provider_id
        seen_session_ids: set[str] = set()
        for index, role in enumerate(roles, start=1):
            work_item_id = f"assessment-{index:02d}-{role['role_id'].lower().replace(' ', '-')}"
            packet = {
                "work_item_id": work_item_id,
                "task": task,
                "mode": "READ_ONLY_DOMAIN_ASSESSMENT",
                "role_id": role["role_id"],
                "engineer_charter": role["charter"],
                "capability_profile": role["profile"],
                "instructions": (
                    "Independently assess this task from your specialist domain. Inspect only "
                    "relevant project evidence. Do not edit files. Return a justified, evidence-"
                    "backed recommendation/work proposal or NOT APPLICABLE with a reason. "
                    "Do not claim execution or tests you did not perform."
                ),
                "read_only": True, "allow_file_changes": False,
            }
            entry: dict[str, Any] = {
                "role_id": role["role_id"], "work_item_id": work_item_id,
                "dispatch_state": "NOT DISPATCHED",
            }
            try:
                dispatch = self.factory.dispatch(adapter, role["role_id"], packet)
                session_id = dispatch["runtime_session_id"]
                if session_id in seen_session_ids:
                    raise RuntimeError("Provider reused a runtime session ID; independent Engineer sessions are not verified.")
                seen_session_ids.add(session_id)
                entry["runtime_session_id"] = session_id
                entry["dispatch_state"] = "DISPATCHED"
                report["dispatched"] += 1
                observed = self._wait_for_result(adapter, session_id)
                entry.update(observed)
                if observed["status"] == "COMPLETED" and observed["output_retrieved"]:
                    report["completed"] += 1
                else:
                    report["limitations"].append(
                        f"{role['role_id']}: session did not complete with retrievable output."
                    )
                    report["sessions"].append(entry)
                    break
            except Exception as exc:
                entry["status"] = "FAILED"
                entry["error"] = f"{type(exc).__name__}: {exc}"
                report["limitations"].append(f"{role['role_id']}: {entry['error']}")
                report["sessions"].append(entry)
                break
            report["sessions"].append(entry)

        report["finished_at"] = _now()
        if report["completed"] == 35 and report["dispatched"] == 35:
            report["status"] = "PASS"
        elif report["dispatched"] or report["completed"]:
            report["status"] = "PARTIAL"
        return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(PROJECT_ROOT))
    parser.add_argument("--self-check", action="store_true",
                        help="Check adapters and verify two real independent Engineer sessions.")
    parser.add_argument("--assess-task-json",
                        help="JSON object describing a task; dispatches 35 serial read-only assessments.")
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--poll-interval", type=float, default=2.0)
    args = parser.parse_args()
    controller = AutonomousGovernanceController(
        args.root, timeout_seconds=args.timeout,
        poll_interval_seconds=args.poll_interval,
    )
    if args.assess_task_json:
        try:
            task = json.loads(args.assess_task_json)
            result = controller.assess_all_engineers(task)
        except Exception as exc:
            print(json.dumps({"status": "BLOCKED", "error": str(exc)}, indent=2))
            return 2
    elif args.self_check:
        result = controller.self_check()
    else:
        parser.error("Choose --self-check or --assess-task-json.")
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    return 0 if result.get("overall_status", result.get("status")) == "PASS" else 2



if __name__ == "__main__":
    raise SystemExit(main())
