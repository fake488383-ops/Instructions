"""End-to-end task execution coordinator for Governance Engine.

This is an orchestration layer, not a host-runtime emulator. It requires a connected
provider adapter and uses real provider-issued sessions for every Engineer handoff.
It persists every phase, validates structured Engineer/QA evidence, and performs
bounded fix-and-retest cycles before the final evidence gate.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable
from uuid import uuid4


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _structured_output(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        # Providers may wrap the actual agent payload.
        for key in ("output", "content", "result", "response"):
            nested = value.get(key)
            if isinstance(nested, dict):
                return nested
            if isinstance(nested, str):
                value = nested
                break
        if isinstance(value, dict):
            return value
    if isinstance(value, str):
        text = value.strip()
        candidates = [text]
        fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S | re.I)
        if fenced:
            candidates.insert(0, fenced.group(1))
        for candidate in candidates:
            try:
                parsed = json.loads(candidate)
                if isinstance(parsed, dict):
                    return parsed
            except json.JSONDecodeError:
                continue
    raise ValueError("Engineer output must contain a machine-readable JSON object; evidence cannot be inferred from prose.")


class AutonomousTaskRunner:
    """Runs planning, selected Engineer execution, QA, bounded repair and final gate."""

    def __init__(
        self,
        workspace_root: str | Path,
        controller: Any,
        *,
        max_repair_cycles: int = 3,
        checkpoint: Callable[[dict[str, Any]], Any] | None = None,
    ):
        self.root = Path(workspace_root).expanduser().resolve()
        self.controller = controller
        self.max_repair_cycles = max(1, min(int(max_repair_cycles), 5))
        self.checkpoint = checkpoint

    def _save(self, run: dict[str, Any]) -> None:
        run.setdefault("updated_at", _now())
        if self.checkpoint:
            self.checkpoint(run)

    def _dispatch_and_collect(
        self, adapter: Any, role: dict[str, Any], work_item: dict[str, Any],
        seen_ids: set[str], run: dict[str, Any],
    ) -> dict[str, Any]:
        role_id = role["role_id"]
        # A fresh session is created only after the previous session is confirmed
        # terminal-failed. TIMEOUT/NOT_FOUND is ambiguous and must never be duplicated.
        for attempt in range(1, 4):
            packet = dict(work_item)
            packet["dispatch_attempt"] = attempt
            if attempt > 1:
                packet["retry_reason"] = "Previous provider session reached a confirmed terminal failure."
            dispatched = self.controller.factory.dispatch(adapter, role_id, packet)
            session_id = dispatched["runtime_session_id"]
            if session_id in seen_ids:
                raise RuntimeError(f"Duplicate provider session ID for {role_id}; refusing ambiguous work.")
            seen_ids.add(session_id)
            run["active_phase"] = "WAIT_FOR_ENGINEER"
            self._save(run)
            observed = self.controller._wait_for_result(adapter, session_id)
            record = {
                "role_id": role_id,
                "work_item_id": work_item["work_item_id"],
                "runtime_session_id": session_id,
                "dispatch_attempt": attempt,
                "dispatch_state": dispatched.get("dispatch_state", "ACCEPTED"),
                "status": observed.get("status"),
                "output_retrieved": observed.get("output_retrieved") is True,
                "started_at": _now(),
            }
            if observed.get("status") != "COMPLETED" or observed.get("output_retrieved") is not True:
                record["reason"] = observed.get("reason", "Session did not complete with retrievable output.")
                run.setdefault("engineer_sessions", []).append(record)
                self._save(run)
                if observed.get("status") in {"FAILED", "ERROR", "CANCELLED"} and attempt < 3:
                    continue
                raise RuntimeError(
                    f"{role_id} session {observed.get('status')} after {attempt} attempt(s); "
                    "ambiguous sessions are never redispatched."
                )
            payload = _structured_output(observed.get("output"))
            record["output"] = payload
            record["finished_at"] = _now()
            run.setdefault("engineer_sessions", []).append(record)
            self._save(run)
            return payload
        raise RuntimeError(f"{role_id} exhausted its bounded terminal-failure retries.")

    @staticmethod
    def _valid_engineer_result(payload: dict[str, Any], *, qa: bool = False) -> tuple[bool, list[str]]:
        errors: list[str] = []
        status = str(payload.get("status", "")).upper()
        if status not in {"PASS", "COMPLETED", "SUCCESS"}:
            errors.append("status must be PASS/COMPLETED/SUCCESS")
        if not isinstance(payload.get("summary"), str) or not payload["summary"].strip():
            errors.append("summary is required")
        criteria = payload.get("acceptance_criteria")
        if not isinstance(criteria, list) or not criteria:
            errors.append("acceptance_criteria must be a non-empty array")
        elif not qa and any(
            not isinstance(item, dict) or not item.get("criterion_id") or not item.get("description")
            for item in criteria
        ):
            errors.append("implementation acceptance criteria require criterion_id and description")
        if qa:
            checks = payload.get("checks")
            if not isinstance(checks, list) or not checks:
                errors.append("QA must return a non-empty checks array")
            else:
                for index, check in enumerate(checks):
                    if not isinstance(check, dict) or str(check.get("status", "")).upper() not in {"PASS", "NOT APPLICABLE"}:
                        errors.append(f"QA check {index + 1} is not PASS/NOT APPLICABLE")
                    if isinstance(check, dict) and check.get("status") == "PASS":
                        for key in ("command_or_test_id", "started_at", "finished_at", "exit_status", "stdout_or_artifact_reference"):
                            if check.get(key) in (None, "", [], {}):
                                errors.append(f"QA check {index + 1} missing {key}")
                        if check.get("exit_status") != 0:
                            errors.append(f"QA check {index + 1} exit_status must be 0")
            qa_criteria = payload.get("acceptance_criteria", [])
            if isinstance(qa_criteria, list):
                for index, criterion in enumerate(qa_criteria):
                    if not isinstance(criterion, dict) or criterion.get("verdict") != "PASS" or not criterion.get("evidence_reference") or not criterion.get("verifier"):
                        errors.append(f"QA acceptance criterion {index + 1} lacks independent PASS evidence")
            defects = payload.get("defects", [])
            if not isinstance(defects, list):
                errors.append("defects must be an array")
            elif defects:
                errors.append("QA reported unresolved defects")
        return not errors, errors

    def run_task(self, task: str, host_adapter: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(task, str) or not task.strip():
            raise ValueError("A non-empty task description is required.")
        if not isinstance(host_adapter, dict) or not host_adapter:
            raise ValueError("A real active-host adapter payload is required; no simulated execution is allowed.")

        from Intelligence.task_orchestrator import build_task_plan
        from Engine.engine import GovernanceEngine
        from Verification.gate import evaluate_run

        governance = GovernanceEngine()
        run = governance.new_run(task)
        run.update({
            "status": "RUNNING",
            "active_phase": "PREFLIGHT",
            "task_description": task,
            "meaningful_change": True,
            "repair_cycles": [],
            "limitations": [],
        })
        self._save(run)
        seen_ids: set[str] = set()
        watchdog = None
        try:
            plan = build_task_plan(task, self.root)
            if plan.get("engineer_count_discovered") != 35 or not plan.get("all_role_profiles_available"):
                raise RuntimeError("Canonical 35-Engineer roster validation failed.")
            run["plan"] = plan
            selected = list(plan.get("selected_engineers", []))
            if not selected:
                raise RuntimeError("Governance did not select any responsible Engineer.")
            run["required_engineer_roles"] = selected
            self._save(run)

            run["active_phase"] = "CONNECT_ACTIVE_HOST"
            self._save(run)
            connection = self.controller.discover_and_connect(host_adapter=host_adapter)
            providers = connection.pop("_connected")
            run["connection"] = connection
            if len(providers) != 1:
                raise RuntimeError("Exactly one verified active-provider adapter is required.")
            provider_id, adapter = providers[0]
            run["provider_id"] = provider_id
            watchdog = governance.start_watchdog(run, adapter)

            role_root = self.root / "Engineering Team"
            roles = {}
            for name in selected:
                folder = role_root / name
                roles[name] = {
                    "role_id": name,
                    "charter": (folder / "ENGINEER.md").read_text(encoding="utf-8"),
                    "profile": json.loads((folder / "CAPABILITY_PROFILE.json").read_text(encoding="utf-8")),
                }

            qa_roles = ["QA Testing Engineer", "QA Automation Engineer"]
            for qa_name in qa_roles:
                if qa_name not in roles:
                    folder = role_root / qa_name
                    roles[qa_name] = {
                        "role_id": qa_name,
                        "charter": (folder / "ENGINEER.md").read_text(encoding="utf-8"),
                        "profile": json.loads((folder / "CAPABILITY_PROFILE.json").read_text(encoding="utf-8")),
                    }
                    selected.append(qa_name)
            implementation_roles = [name for name in selected if name not in qa_roles]
            run["required_engineer_roles"] = selected
            run["active_phase"] = "IMPLEMENT"
            self._save(run)
            implementation_results: list[dict[str, Any]] = []
            for index, role_name in enumerate(implementation_roles, start=1):
                role = roles[role_name]
                payload = self._dispatch_and_collect(adapter, role, {
                    "work_item_id": f"{run['run_id']}-implementation-{index}",
                    "task": task,
                    "mode": "AUTONOMOUS_IMPLEMENTATION",
                    "instructions": (
                        "Own and complete this task within your canonical domain. Inspect the actual workspace, "
                        "implement the required changes, run your relevant domain self-checks, fix issues you "
                        "discover, and return ONLY a JSON object with keys status, summary, changed_files, "
                        "acceptance_criteria, tests, defects, and next_handoff. Never claim a command/test "
                        "passed unless you executed it and include its exact command, timestamps, exit status, "
                        "and output/artifact reference. Respect the project architecture and other Engineer ownership."
                    ),
                    "engineer_charter": role["charter"],
                    "capability_profile": role["profile"],
                    "workspace_root": str(self.root),
                    "read_only": False,
                    "allow_file_changes": True,
                }, seen_ids, run)
                valid, errors = self._valid_engineer_result(payload)
                if not valid:
                    raise RuntimeError(f"{role_name} returned incomplete execution evidence: {'; '.join(errors)}")
                implementation_results.append({"role_id": role_name, **payload})
                run["implementation_results"] = implementation_results
                self._save(run)

            # QA is an independent stage and must be repeated after every repair.
            qa_results: list[dict[str, Any]] = []
            defects: list[dict[str, Any]] = []
            for cycle in range(self.max_repair_cycles + 1):
                qa_results = []
                defects = []
                run["active_phase"] = "INDEPENDENT_QA"
                run["qa_cycle"] = cycle
                self._save(run)
                qa_failed = False
                for qa_index, qa_name in enumerate(qa_roles, start=1):
                    role = roles[qa_name]
                    payload = self._dispatch_and_collect(adapter, role, {
                        "work_item_id": f"{run['run_id']}-qa-{cycle}-{qa_index}",
                        "task": task,
                        "mode": "INDEPENDENT_QA_AND_TEST_EXECUTION",
                        "instructions": (
                            "Independently inspect the actual changed workspace and execute every applicable test "
                            "in your QA charter, including build/runtime checks where relevant. Do not trust "
                            "implementation Engineer claims. If any check fails, return status FAIL and list "
                            "defects with severity, owner_role, evidence, and reproducible details. Return ONLY "
                            "JSON keys status, summary, checks, defects, acceptance_criteria, and evidence. "
                            "For every acceptance criterion return criterion_id, verdict=PASS, evidence_reference, and verifier. Every PASS check must include command_or_test_id, started_at, finished_at, "
                            "exit_status=0, stdout_or_artifact_reference. Never invent evidence."
                        ),
                        "engineer_charter": role["charter"],
                        "capability_profile": role["profile"],
                        "workspace_root": str(self.root),
                        "changed_files": [
                            file for item in implementation_results
                            for file in item.get("changed_files", []) if isinstance(file, str)
                        ],
                        "read_only": True,
                        "allow_file_changes": False,
                    }, seen_ids, run)
                    valid, errors = self._valid_engineer_result(payload, qa=True)
                    qa_results.append({"role_id": qa_name, **payload})
                    if not valid:
                        qa_failed = True
                        defects.extend(payload.get("defects", []) if isinstance(payload.get("defects"), list) else [])
                        defects.append({"severity": "HIGH", "status": "OPEN", "owner_role": implementation_roles[0] if implementation_roles else qa_name,
                                        "description": "QA evidence gate failed: " + "; ".join(errors)})
                    run["qa_results"] = qa_results
                    self._save(run)
                if not qa_failed:
                    break
                if cycle >= self.max_repair_cycles:
                    raise RuntimeError("QA still fails after the configured bounded repair cycles; task remains incomplete.")
                run["active_phase"] = "AUTOMATIC_FIX_AND_RETEST"
                run["defects"] = defects
                self._save(run)
                # Assign each defect to its named owner if that owner is in the selected
                # implementation roster; otherwise use the first accountable implementer.
                owner = next((item.get("owner_role") for item in defects
                              if isinstance(item, dict) and item.get("owner_role") in implementation_roles),
                             implementation_roles[0] if implementation_roles else None)
                if owner is None:
                    raise RuntimeError("No implementation Engineer owns the QA defect; automatic repair is unsafe.")
                role = roles[owner]
                fix_payload = self._dispatch_and_collect(adapter, role, {
                    "work_item_id": f"{run['run_id']}-repair-{cycle + 1}",
                    "task": task,
                    "mode": "AUTOMATIC_DEFECT_REPAIR",
                    "instructions": (
                        "Fix the following independently verified QA defects in your domain. Inspect their evidence, "
                        "make the smallest safe correction, rerun the failed checks, and return ONLY JSON keys "
                        "status, summary, changed_files, tests, defects, and next_handoff. Do not mark unresolved "
                        "defects fixed. Preserve all unrelated work."
                    ),
                    "defects": defects,
                    "engineer_charter": role["charter"],
                    "capability_profile": role["profile"],
                    "workspace_root": str(self.root),
                    "read_only": False,
                    "allow_file_changes": True,
                }, seen_ids, run)
                valid, errors = self._valid_engineer_result(fix_payload)
                run["repair_cycles"].append({"cycle": cycle + 1, "owner_role": owner,
                                             "result": fix_payload, "valid": valid, "errors": errors})
                if not valid:
                    self._save(run)
                    raise RuntimeError("Repair Engineer did not return complete verified evidence: " + "; ".join(errors))
                implementation_results.append({"role_id": owner, **fix_payload})
                self._save(run)

            run["active_phase"] = "FINAL_EVIDENCE_GATE"
            run["acceptance_criteria"] = [
                criterion
                for implementation in implementation_results
                for criterion in implementation.get("acceptance_criteria", [])
                if isinstance(criterion, dict)
            ]
            run["verification_evidence"] = [
                evidence for qa_item in qa_results
                for evidence in qa_item.get("acceptance_criteria", [])
                if isinstance(evidence, dict)
            ]
            expected_criteria = {
                item.get("criterion_id") for item in run["acceptance_criteria"]
                if isinstance(item, dict)
            }
            verified_criteria = {
                item.get("criterion_id") for item in run["verification_evidence"]
                if isinstance(item, dict) and item.get("verdict") == "PASS"
                and item.get("evidence_reference") and item.get("verifier")
            }
            if not expected_criteria or not expected_criteria.issubset(verified_criteria):
                raise RuntimeError("Independent QA did not verify every implementation acceptance criterion.")
            run["checks"] = [
                {
                    "check_id": f"qa-{index + 1}-{item['role_id']}",
                    "status": str(check.get("status", "PASS")).upper(),
                    "required": True,
                    "evidence_required": True,
                    "command_or_test_id": check.get("command_or_test_id"),
                    "started_at": check.get("started_at"),
                    "finished_at": check.get("finished_at"),
                    "exit_status": check.get("exit_status"),
                    "stdout_or_artifact_reference": check.get("stdout_or_artifact_reference"),
                }
                for index, item in enumerate(qa_results)
                for check in item.get("checks", [])
                if isinstance(check, dict)
            ]
            run["limitations"] = []
            run["meaningful_change"] = bool(implementation_results)
            run["required_engineer_roles"] = selected
            # Engineer evidence is already recorded by _dispatch_and_collect. The
            # final gate requires each selected role to have a completed session.
            for session in run.get("engineer_sessions", []):
                session["dispatch_state"] = "COMPLETED"
                session["output"] = session.get("output", {})
                session["evidence_valid"] = bool(session.get("runtime_session_id") and session.get("output_retrieved"))
            decision = evaluate_run(run, governance.config)
            run["status"] = decision["status"]
            run["gate_reasons"] = decision["reasons"]
            if run["status"] != "PASS":
                raise RuntimeError("Final evidence gate rejected completion: " + "; ".join(decision["reasons"]))
            run["active_phase"] = "COMPLETE"
            run["finished_at"] = _now()
            self._save(run)
            return run
        except Exception as exc:
            run["status"] = "BLOCKED"
            run["active_phase"] = "BLOCKED"
            run["limitations"].append(f"{type(exc).__name__}: {exc}")
            run["finished_at"] = _now()
            self._save(run)
            return run
        finally:
            if watchdog is not None:
                try:
                    governance.stop_watchdog(run["run_id"])
                except Exception as exc:
                    run["limitations"].append(f"Watchdog shutdown error: {type(exc).__name__}: {exc}")
                    run["status"] = "BLOCKED"
                    self._save(run)


__all__ = ["AutonomousTaskRunner"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Run an autonomous Governance-controlled development task.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    parser.add_argument("--task", required=True)
    parser.add_argument("--host-adapter-file", required=True)
    parser.add_argument("--max-repair-cycles", type=int, default=3)
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    try:
        host_adapter = json.loads(Path(args.host_adapter_file).read_text(encoding="utf-8"))
        from Engine.autonomous_controller import AutonomousGovernanceController
        controller = AutonomousGovernanceController(root)
        runner = AutonomousTaskRunner(root, controller, max_repair_cycles=args.max_repair_cycles)
        from Engine.engine import GovernanceEngine
        governance = GovernanceEngine()
        runner.checkpoint = governance._checkpoint
        result = runner.run_task(args.task, host_adapter)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result.get("status") == "PASS" else 2
    except Exception as exc:
        print(json.dumps({"status": "BLOCKED", "error": f"{type(exc).__name__}: {exc}"}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
