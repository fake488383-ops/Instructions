"""Autonomous Governance Engine runtime controller.

Performs real adapter discovery/handshakes, independent-session smoke checks,
and Governance-owned selection/activation of relevant canonical Engineer roles.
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

from Agent.adapter_factory import AdapterFactory, AdapterFactoryError, default_provider_id  # noqa: E402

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

    def discover_and_connect(self, host_adapter: dict[str, Any] | None = None) -> dict[str, Any]:
        bootstrap = None
        if host_adapter is not None:
            if not isinstance(host_adapter, dict):
                raise ValueError("host_adapter must be an object supplied by the active host.")
            active_provider_id = host_adapter.get("provider_id")
            if not isinstance(active_provider_id, str) or not active_provider_id.strip():
                raise ValueError("The active host must supply its own provider_id.")
            bootstrap = self.factory.ensure_adapter(**host_adapter)
        else:
            active_provider_id = default_provider_id()

        # Diagnose and repair only generated wrapper damage before discovery.
        # Provider bridge code, credentials and host configuration are never rewritten.
        if active_provider_id:
            diagnosis = self.factory.diagnose_provider(active_provider_id)
            if diagnosis.get("stage") == "ADAPTER_ENTRYPOINT" and diagnosis.get("status") == "BROKEN":
                try:
                    bootstrap = self.factory.repair_generated_wrapper(active_provider_id)
                except Exception as exc:
                    bootstrap = {"status": "REPAIR_BLOCKED",
                                 "reason": f"{type(exc).__name__}: {exc}"}
        all_discovered = self.factory.discover()
        # Never dispatch through another installed agent's adapter. Each active
        # host is an independent entry point and may use only its own provider bridge.
        discovered = [
            item for item in all_discovered
            if active_provider_id and item["provider_id"] == active_provider_id
        ][:MAX_ADAPTERS]
        attempts: list[dict[str, Any]] = []
        connected: list[tuple[str, Any]] = []
        for item in discovered:
            provider_id = item["provider_id"]
            try:
                handshake = {"status": "NOT VERIFIED", "connected": False}
                recovery_events: list[dict[str, Any]] = []
                # Re-import on each attempt so stale in-memory bridge state is not reused.
                # A different recovery action is allowed only when the live provider
                # explicitly advertises it and implements the corresponding callable.
                for attempt in range(1, 4):
                    try:
                        adapter = self.factory.load(provider_id)
                        advertised = adapter.report_supported_agent_dispatch()
                        handshake = self.factory.connect(adapter)
                    except Exception as attempt_exc:
                        adapter = None
                        advertised = {}
                        handshake = {
                            "status": "FAILED", "connected": False,
                            "reason": f"{type(attempt_exc).__name__}: {attempt_exc}",
                        }
                    handshake["connection_attempt"] = attempt
                    if handshake.get("connected") is True:
                        break
                    actions = advertised.get("recovery_actions", []) if isinstance(advertised, dict) else []
                    if attempt < 3 and actions and adapter is not None and callable(getattr(adapter, "recover_connection", None)):
                        action = actions[min(attempt - 1, len(actions) - 1)]
                        if isinstance(action, str) and action.strip():
                            try:
                                recovery = adapter.recover_connection(action, {
                                    "provider_id": provider_id,
                                    "failure": handshake,
                                    "attempt": attempt,
                                })
                                recovery_events.append({"action": action, "result": recovery})
                            except Exception as recovery_exc:
                                recovery_events.append({
                                    "action": action,
                                    "status": "FAILED",
                                    "error": f"{type(recovery_exc).__name__}: {recovery_exc}",
                                })
                    if attempt < 3:
                        time.sleep(min(2 ** (attempt - 1), 4))
                handshake["recovery_events"] = recovery_events
            except Exception as exc:
                handshake = {"status": "FAILED", "connected": False,
                             "reason": f"{type(exc).__name__}: {exc}"}
                adapter = None
            attempts.append({
                "provider_id": provider_id,
                "diagnostics": self.factory.diagnose_provider(provider_id),
                **handshake,
            })
            if adapter is not None and handshake.get("connected") is True:
                connected.append((provider_id, adapter))
        return {
            "adapter_bootstrap": bootstrap,
            "active_provider_id": active_provider_id,
            "ignored_other_provider_adapter_count": len(all_discovered) - len(discovered),
            "discovered_adapter_count": len(discovered),
            "connection_attempts": attempts,
            "connected_providers": [provider for provider, _ in connected],
            "status": "CONNECTED" if connected else (
                "BLOCKED" if not active_provider_id or not discovered else "NOT VERIFIED"
            ),
            "reason": (
                "Active host identity is unavailable; refusing to connect an unrelated provider adapter."
                if not active_provider_id else None
            ),
            "_connected": connected,
        }

    def _wait_for_result(self, adapter: Any, session_id: str) -> dict[str, Any]:
        deadline = time.monotonic() + self.timeout_seconds
        last_status: dict[str, Any] = {}
        while time.monotonic() < deadline:
            try:
                value = adapter.retrieve_session_status(session_id)
            except Exception as exc:
                last_status = {"state": "STATUS_POLL_ERROR",
                               "error": f"{type(exc).__name__}: {exc}"}
                time.sleep(self.poll_interval_seconds)
                continue
            if not isinstance(value, dict):
                last_status = {"state": "INVALID_STATUS_RESPONSE"}
                time.sleep(self.poll_interval_seconds)
                continue
            last_status = value
            state = str(value.get("state", value.get("status", ""))).upper()
            if state in {"NOT_FOUND", "UNKNOWN_SESSION", "SESSION_EXPIRED", "EXPIRED"}:
                return {"status": state, "session_status": last_status,
                        "output_retrieved": False,
                        "reason": "Provider no longer exposes this runtime session."}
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
        output = None
        last_output_error = None
        for attempt in range(1, 4):
            try:
                output = adapter.retrieve_session_output(session_id)
                if isinstance(output, (dict, str)) and output:
                    break
                last_output_error = "Provider returned an empty output payload."
            except Exception as exc:
                last_output_error = f"{type(exc).__name__}: {exc}"
            if attempt < 3:
                time.sleep(min(2 ** (attempt - 1), 4))
        if not isinstance(output, (dict, str)) or not output:
            raise RuntimeError("Provider output retrieval failed after 3 attempts: " + str(last_output_error))
        if isinstance(output, dict):
            for identity_key in ("runtime_session_id", "session_id"):
                returned_id = output.get(identity_key)
                if returned_id and returned_id != session_id:
                    raise RuntimeError(
                        f"Retrieved output belongs to a different session ({identity_key} mismatch)."
                    )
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

    def self_check(self, host_adapter: dict[str, Any] | None = None) -> dict[str, Any]:
        connection = self.discover_and_connect(host_adapter=host_adapter)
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
    def assess_selected_engineers(self, task: dict[str, Any],
                                  host_adapter: dict[str, Any] | None = None) -> dict[str, Any]:
        """Evaluate all 35 profiles, then dispatch only Governance-selected Engineers."""
        if not isinstance(task, dict) or not task:
            raise ValueError("A non-empty task object is required")
        roles = _load_roles(self.root / "Engineering Team")
        engineers_root = self.root / "Engineering Team"
        if str(engineers_root) not in sys.path:
            sys.path.insert(0, str(engineers_root))
        from role_selector import rank_engineers

        profile_inputs = [{**role["profile"], "name": role["role_id"]} for role in roles]
        task_text = " ".join(str(task.get(key, "")) for key in ("title", "description", "task"))
        import re
        documentation_only = bool(task.get("documentation_only")) or (
            bool(re.search(r"\b(documentation|docs|readme|markdown|typo|spelling)\b", task_text.lower()))
            and not bool(re.search(
                r"\b(implement|code|bug|fix|feature|runtime|build|test|refactor|api|ui|frontend|backend|database|integration|deploy|release)\b",
                task_text.lower(),
            ))
        )
        selection = rank_engineers(task, profile_inputs)
        selected_names = [item["name"] for item in selection["selected_engineers"]]
        explicit_roles = task.get("required_engineer_roles", [])
        if isinstance(explicit_roles, list):
            known_roles = {role["role_id"] for role in roles}
            selected_names.extend(
                name for name in explicit_roles
                if isinstance(name, str) and name in known_roles and name not in selected_names
            )
        if not documentation_only:
            for qa_role in ("QA Testing Engineer", "QA Automation Engineer"):
                if qa_role not in selected_names:
                    selected_names.append(qa_role)
        selected_names = [role["role_id"] for role in roles if role["role_id"] in selected_names]

        report: dict[str, Any] = {
            "started_at": _now(), "task": task,
            "assessment_mode": "GOVERNANCE_PROFILE_EVALUATION_SELECTIVE_DISPATCH",
            "profiles_evaluated": len(roles), "expected_profiles": 35,
            "selected_engineers": selected_names,
            "expected_engineers": len(selected_names),
            "dispatched": 0, "completed": 0, "sessions": [],
            "provider_attempts": [], "selection_status": selection["selection_status"],
            "selection_rationale": selection["selected_engineers"],
            "status": "BLOCKED", "limitations": [],
        }
        if not selected_names:
            report["status"] = "NO_CONFIDENT_MATCH"
            report["limitations"].append(
                "Governance evaluated all 35 profiles but found no confident role match. "
                "No Engineer was activated; review task scope or explicitly required roles."
            )
            report["finished_at"] = _now()
            return report

        connection = self.discover_and_connect(host_adapter=host_adapter)
        providers = connection.pop("_connected")
        report["provider_attempts"] = connection["connection_attempts"]
        if not providers:
            report["limitations"].append("No verified live provider adapter is connected.")
            report["finished_at"] = _now()
            return report

        provider_id, adapter = providers[0]
        report["provider_id"] = provider_id
        role_by_id = {role["role_id"]: role for role in roles}
        seen_session_ids: set[str] = set()
        for index, role_id in enumerate(selected_names, start=1):
            role = role_by_id[role_id]
            work_item_id = f"task-assessment-{index:02d}-{role_id.lower().replace(' ', '-')}"
            packet = {
                "work_item_id": work_item_id, "task": task,
                "mode": "GOVERNANCE_SELECTED_ENGINEER_ASSESSMENT",
                "role_id": role_id, "engineer_charter": role["charter"],
                "capability_profile": role["profile"],
                "instructions": (
                    "Governance selected you because your specialist profile matches this task. "
                    "Independently validate the assigned domain scope, inspect relevant project "
                    "evidence, identify dependencies and risks, then return a bounded work proposal "
                    "or justified NOT APPLICABLE. Do not edit files during this assessment. "
                    "Do not claim execution or tests you did not perform."
                ),
                "read_only": True, "allow_file_changes": False,
            }
            entry: dict[str, Any] = {
                "role_id": role_id, "work_item_id": work_item_id,
                "dispatch_state": "NOT DISPATCHED",
            }
            try:
                dispatch = self.factory.dispatch(adapter, role_id, packet)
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
                        f"{role_id}: session did not complete with retrievable output."
                    )
                    report["sessions"].append(entry)
                    break
            except Exception as exc:
                entry["status"] = "FAILED"
                entry["error"] = f"{type(exc).__name__}: {exc}"
                report["limitations"].append(f"{role_id}: {entry['error']}")
                report["sessions"].append(entry)
                break
            report["sessions"].append(entry)

        report["finished_at"] = _now()
        if report["completed"] == len(selected_names) and report["dispatched"] == len(selected_names):
            report["status"] = "PASS"
        elif report["dispatched"] or report["completed"]:
            report["status"] = "PARTIAL"
        return report

    def assess_all_engineers(self, task: dict[str, Any]) -> dict[str, Any]:
        """Backward-compatible alias; task runs use Governance-selected activation."""
        return self.assess_selected_engineers(task)

    def _framework_audit(self) -> dict[str, Any]:
        """Run the existing framework validator and return evidence-backed findings."""
        import importlib.util
        validator = self.root / "Governance Engine" / "bootstrap.py"
        if not validator.is_file():
            raise RuntimeError("Governance Engine/bootstrap.py is missing; self-improvement audit cannot run.")
        spec = importlib.util.spec_from_file_location("governance_bootstrap_validator", validator)
        if spec is None or spec.loader is None:
            raise RuntimeError("Unable to load the framework validator.")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.validate_framework(self.root)
        if not isinstance(result, dict) or not isinstance(result.get("checks"), list):
            raise RuntimeError("Framework validator returned an invalid result.")
        findings = [
            {"check": item.get("check", "Unnamed check"),
             "detail": item.get("detail", ""),
             "status": item.get("status", "UNKNOWN")}
            for item in result["checks"] if item.get("status") != "PASS"
        ]
        return {"audit": result, "findings": findings}

    @staticmethod
    def _rank_owners(findings: list[dict[str, Any]], roles: list[dict[str, Any]]) -> list[tuple[dict[str, Any], str]]:
        """Map each finding to the strongest existing Engineer profile; never invent roles."""
        assignments: list[tuple[dict[str, Any], str]] = []
        used: set[str] = set()
        for finding in findings:
            words = set((str(finding.get("check", "")) + " " +
                         str(finding.get("detail", ""))).lower().replace("/", " ").replace("_", " ").split())
            ranked = []
            for role in roles:
                if role["role_id"] in used:
                    continue
                profile = role["profile"]
                corpus = " ".join([
                    role["role_id"], str(profile.get("domain_summary", "")),
                    " ".join(map(str, profile.get("task_keywords", []))),
                    " ".join(map(str, profile.get("capabilities", []))),
                ]).lower()
                tokens = set(corpus.replace("/", " ").replace("_", " ").split())
                score = len(words & tokens)
                if score:
                    ranked.append((score, role["role_id"], role))
            if ranked:
                ranked.sort(key=lambda item: (-item[0], item[1]))
                owner = ranked[0][2]
                used.add(owner["role_id"])
                assignments.append((finding, owner["role_id"]))
        return assignments

    def autonomous_improvement_cycle(self, *, max_repairs: int = 5) -> dict[str, Any]:
        """Audit the project, delegate bounded fixes to real Engineers, then re-audit."""
        initial = self._framework_audit()
        report: dict[str, Any] = {
            "started_at": _now(),
            "mode": "AUTONOMOUS_SELF_IMPROVEMENT",
            "initial_audit_status": "PASS" if not initial["findings"] else "ISSUES_FOUND",
            "initial_findings": initial["findings"],
            "delegations": [],
            "final_audit": None,
            "status": "NOT VERIFIED",
            "limitations": [],
        }
        if not initial["findings"]:
            report["final_audit"] = {"status": "PASS", "findings": []}
            report["status"] = "PASS"
            report["finished_at"] = _now()
            return report

        connection = self.discover_and_connect()
        providers = connection.pop("_connected")
        report["provider_attempts"] = connection["connection_attempts"]
        if not providers:
            report["status"] = "BLOCKED"
            report["limitations"].append(
                "Audit found improvement work, but no live host adapter completed a real handshake. "
                "No Engineer work was simulated or claimed."
            )
            report["finished_at"] = _now()
            return report

        roles = _load_roles(self.root / "Engineering Team")
        assignments = self._rank_owners(initial["findings"], roles)[:max(1, min(int(max_repairs), 10))]
        if not assignments:
            report["status"] = "BLOCKED"
            report["limitations"].append(
                "No existing Engineer profile could be matched confidently to the detected findings."
            )
            report["finished_at"] = _now()
            return report

        provider_id, adapter = providers[0]
        report["provider_id"] = provider_id
        for index, (finding, role_id) in enumerate(assignments, start=1):
            packet = {
                "work_item_id": f"self-improvement-{index:02d}",
                "task": "Autonomous project and Governance Engine self-improvement",
                "objective": (
                    "Investigate and correct this evidence-backed framework finding: "
                    + str(finding.get("check")) + ". Details: " + str(finding.get("detail"))
                ),
                "acceptance_criteria": [
                    "Fix the underlying cause, not merely suppress the failed check.",
                    "Preserve existing architecture, user data, required files and security controls.",
                    "Do not create duplicate systems or unnecessary root-level files/folders.",
                    "Run relevant tests and report exact changed paths and test evidence.",
                    "If the fix is unsafe, ambiguous, or requires unavailable permissions, explain and stop."
                ],
                "scope": {"finding": finding, "workspace_root": str(self.root)},
                "mode": "BOUNDED_IMPLEMENTATION",
                "read_only": False,
                "allow_file_changes": True,
                "destructive_actions_allowed": False,
                "external_actions_allowed": False,
            }
            entry = {"finding": finding, "role_id": role_id}
            try:
                dispatched = self.factory.dispatch(adapter, role_id, packet)
                session_id = dispatched["runtime_session_id"]
                entry["runtime_session_id"] = session_id
                entry["dispatch_state"] = dispatched.get("dispatch_state", "ACCEPTED")
                observed = self._wait_for_result(adapter, session_id)
                entry.update({key: value for key, value in observed.items() if key != "output"})
                entry["output"] = observed.get("output")
                report["delegations"].append(entry)
                if observed.get("status") != "COMPLETED" or not observed.get("output_retrieved"):
                    report["limitations"].append(
                        f"{role_id} did not return a completed, retrievable result; remaining work stopped."
                    )
                    break
            except Exception as exc:
                entry["status"] = "FAILED"
                entry["error"] = f"{type(exc).__name__}: {exc}"
                report["delegations"].append(entry)
                report["limitations"].append("Engineer dispatch failed; remaining work stopped.")
                break

        # Re-run the same independent validator; Engineer claims alone never count as a fix.
        final = self._framework_audit()
        report["final_audit"] = {
            "status": "PASS" if not final["findings"] else "ISSUES_REMAIN",
            "findings": final["findings"],
            "framework_validated": final["audit"].get("framework_validated", False),
        }
        completed = all(item.get("status") == "COMPLETED" and item.get("output_retrieved")
                        for item in report["delegations"])
        if not final["findings"] and completed:
            report["status"] = "PASS"
        elif report["delegations"]:
            report["status"] = "PARTIAL"
        else:
            report["status"] = "BLOCKED"
        report["finished_at"] = _now()
        return report


    def initial_readiness(self, host_adapter: dict[str, Any]) -> dict[str, Any]:
        """Run the complete one-time readiness gate: live host plus 35 real Engineer sessions.

        A PASS receipt is written only after every canonical role has a unique runtime
        session, terminal success status and independently retrieved non-empty output.
        """
        import hashlib
        import os
        import tempfile

        started_at = _now()
        result: dict[str, Any] = {
            "mode": "INITIAL_FRAMEWORK_READINESS",
            "started_at": started_at,
            "status": "BLOCKED",
            "expected_engineers": 35,
            "completed_engineers": 0,
            "sessions": [],
            "limitations": [],
            "receipt_path": None,
        }
        if not isinstance(host_adapter, dict) or not host_adapter:
            result["limitations"].append(
                "The active host did not provide a real host_adapter bridge payload. "
                "No adapter can be generated or connected from AGENTS.md text alone."
            )
            result["finished_at"] = _now()
            return result

        try:
            roles = _load_roles(self.root / "Engineering Team")
            connection = self.discover_and_connect(host_adapter=host_adapter)
            providers = connection.pop("_connected")
            result["connection"] = connection
            if not providers:
                result["limitations"].append(
                    "Active provider adapter did not establish a verified live connection."
                )
                result["finished_at"] = _now()
                return result

            provider_id, adapter = providers[0]
            result["provider_id"] = provider_id

            # Reuse a readiness receipt only when framework, provider bridge and
            # host version fingerprints still match and all 35 stored evidences
            # are complete and unique. The live connection above is always fresh.
            fingerprint = hashlib.sha256()
            fingerprint.update((self.root / "AGENTS.md").read_bytes())
            contract_path = self.root / "Governance Engine" / "ENGINEERING_CONTRACT.md"
            if contract_path.is_file():
                fingerprint.update(contract_path.read_bytes())
            for role in roles:
                fingerprint.update(role["role_id"].encode("utf-8"))
                fingerprint.update(json.dumps(role["profile"], sort_keys=True).encode("utf-8"))
                fingerprint.update(role["charter"].encode("utf-8"))
            provider_dir = self.root / "Governance Engine" / "Adapters" / provider_id
            for asset in (provider_dir / "runtime_capabilities.json", provider_dir / "bridge.py"):
                if asset.is_file():
                    fingerprint.update(asset.read_bytes())
            fingerprint.update(str(host_adapter.get("provider_version", "")).encode("utf-8"))
            fingerprint_value = fingerprint.hexdigest()
            receipt_path = (
                self.root / "Governance Engine" / "Data" / "readiness" /
                "readiness_receipt.json"
            )
            try:
                prior = json.loads(receipt_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                prior = {}
            prior_sessions = prior.get("sessions", []) if isinstance(prior, dict) else []
            prior_ids = [
                item.get("runtime_session_id") for item in prior_sessions
                if isinstance(item, dict) and item.get("runtime_session_id")
            ]
            reusable = (
                prior.get("status") == "PASS"
                and prior.get("workspace_fingerprint_sha256") == fingerprint_value
                and prior.get("provider_id") == provider_id
                and prior.get("engineer_count") == 35
                and prior.get("unique_runtime_sessions") == 35
                and len(prior_sessions) == 35
                and len(set(prior_ids)) == 35
                and all(
                    item.get("status") == "COMPLETED"
                    and item.get("output_retrieved") is True
                    for item in prior_sessions if isinstance(item, dict)
                )
            )
            if reusable:
                result["status"] = "PASS"
                result["completed_engineers"] = 35
                result["sessions"] = prior_sessions
                result["receipt_path"] = str(receipt_path)
                result["receipt_reused"] = True
                result["finished_at"] = _now()
                return result

            seen_ids: set[str] = set()
            for index, role in enumerate(roles, start=1):
                role_id = role["role_id"]
                probe_id = f"initial-readiness-{index:02d}-{role_id.lower().replace(' ', '-')}"
                entry: dict[str, Any] = {"role_id": role_id, "work_item_id": probe_id}
                try:
                    packet = {
                        "work_item_id": probe_id,
                        "task": "One-time Governance framework readiness verification",
                        "objective": (
                            "Read your supplied canonical Engineer charter and capability profile. "
                            "Return a role-specific readiness response identifying your role, "
                            "scope, one relevant responsibility, and confirmation that this was "
                            "an independent runtime session. Do not modify files, run builds, "
                            "install tools, or create folders."
                        ),
                        "role_id": role_id,
                        "engineer_charter": role["charter"],
                        "capability_profile": role["profile"],
                        "mode": "READ_ONLY_INITIAL_READINESS_PROBE",
                        "read_only": True,
                        "allow_file_changes": False,
                        "required_output": [
                            "work_item_id", "role_id", "runtime_session_id",
                            "readiness_status", "role_scope"
                        ],
                    }
                    dispatched = self.factory.dispatch(adapter, role_id, packet)
                    session_id = dispatched["runtime_session_id"]
                    if session_id in seen_ids:
                        raise RuntimeError("Provider reused a session ID; Engineer independence is not verified.")
                    seen_ids.add(session_id)
                    entry["runtime_session_id"] = session_id
                    entry["dispatch_state"] = dispatched.get("dispatch_state", "ACCEPTED")
                    observed = self._wait_for_result(adapter, session_id)
                    entry["status"] = observed.get("status")
                    entry["output_retrieved"] = observed.get("output_retrieved", False)
                    output = observed.get("output")
                    if isinstance(output, dict):
                        entry["output_sha256"] = hashlib.sha256(
                            json.dumps(output, sort_keys=True, default=str).encode("utf-8")
                        ).hexdigest()
                    elif isinstance(output, str):
                        entry["output_sha256"] = hashlib.sha256(output.encode("utf-8")).hexdigest()
                    if entry["status"] != "COMPLETED" or not entry["output_retrieved"]:
                        entry["reason"] = observed.get("reason", "Completed status and output are both required.")
                        result["sessions"].append(entry)
                        result["limitations"].append(
                            f"{role_id}: readiness probe did not complete with retrievable output; "
                            "remaining probes were stopped to avoid false readiness."
                        )
                        break
                    result["completed_engineers"] += 1
                    result["sessions"].append(entry)
                except Exception as exc:
                    entry["status"] = "FAILED"
                    entry["error"] = f"{type(exc).__name__}: {exc}"
                    result["sessions"].append(entry)
                    result["limitations"].append(
                        f"{role_id}: real readiness dispatch/collection failed; remaining probes stopped."
                    )
                    break

            if result["completed_engineers"] == 35 and len(seen_ids) == 35:
                receipt = {
                    "schema_version": "1.0.0",
                    "readiness_version": 1,
                    "status": "PASS",
                    "completed_at": _now(),
                    "workspace_fingerprint_sha256": fingerprint_value,
                    "provider_id": provider_id,
                    "engineer_count": 35,
                    "unique_runtime_sessions": 35,
                    "sessions": result["sessions"],
                }
                receipt_dir = self.root / "Governance Engine" / "Data" / "readiness"
                receipt_dir.mkdir(parents=True, exist_ok=True)
                receipt_path = receipt_dir / "readiness_receipt.json"
                fd, temporary = tempfile.mkstemp(prefix=".readiness-", suffix=".tmp", dir=receipt_dir)
                try:
                    with os.fdopen(fd, "w", encoding="utf-8") as stream:
                        json.dump(receipt, stream, ensure_ascii=False, indent=2)
                        stream.flush()
                        os.fsync(stream.fileno())
                    os.replace(temporary, receipt_path)
                finally:
                    if os.path.exists(temporary):
                        os.unlink(temporary)
                result["receipt_path"] = str(receipt_path)
                result["status"] = "PASS"
            else:
                result["limitations"].append(
                    f"Readiness incomplete: {result['completed_engineers']}/35 Engineers completed "
                    "with unique sessions and independently retrieved outputs."
                )
        except Exception as exc:
            result["limitations"].append(f"{type(exc).__name__}: {exc}")
        result["finished_at"] = _now()
        return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(PROJECT_ROOT))
    parser.add_argument("--self-check", action="store_true",
                        help="Check adapters and verify two real independent Engineer sessions.")
    parser.add_argument("--initial-readiness", action="store_true",
                        help="Run the one-time readiness gate with 35 real, independently verified Engineer sessions.")
    parser.add_argument("--host-adapter-file",
                        help="Path to a temporary JSON payload generated from the active host documented callable APIs.")
    parser.add_argument("--autonomous-cycle", action="store_true",
                        help="Audit the framework, delegate bounded fixes to real Engineers, then independently re-audit.")
    parser.add_argument("--max-repairs", type=int, default=5,
                        help="Maximum distinct Engineer repair tasks in one bounded cycle (1-10).")
    parser.add_argument("--assess-task-json",
                        help="JSON task description; Governance evaluates all 35 profiles and dispatches only selected Engineers.")
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--poll-interval", type=float, default=2.0)
    args = parser.parse_args()
    controller = AutonomousGovernanceController(
        args.root, timeout_seconds=args.timeout,
        poll_interval_seconds=args.poll_interval,
    )
    if args.initial_readiness:
        try:
            if not args.host_adapter_file:
                raise ValueError("--initial-readiness requires --host-adapter-file; no placeholder adapter is allowed.")
            adapter_payload = json.loads(Path(args.host_adapter_file).read_text(encoding="utf-8"))
            result = controller.initial_readiness(adapter_payload)
        except Exception as exc:
            result = {"status": "BLOCKED", "error": f"{type(exc).__name__}: {exc}"}
    elif args.autonomous_cycle:
        try:
            result = controller.autonomous_improvement_cycle(max_repairs=args.max_repairs)
        except Exception as exc:
            print(json.dumps({"status": "BLOCKED", "error": f"{type(exc).__name__}: {exc}"}, indent=2))
            return 2
    elif args.assess_task_json:
        try:
            task = json.loads(args.assess_task_json)
            result = controller.assess_selected_engineers(task)
        except Exception as exc:
            print(json.dumps({"status": "BLOCKED", "error": str(exc)}, indent=2))
            return 2
    elif args.self_check:
        result = controller.self_check()
    else:
        parser.error("Choose --initial-readiness, --self-check, --autonomous-cycle or --assess-task-json.")
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    return 0 if result.get("overall_status", result.get("status")) == "PASS" else 2



if __name__ == "__main__":
    raise SystemExit(main())
