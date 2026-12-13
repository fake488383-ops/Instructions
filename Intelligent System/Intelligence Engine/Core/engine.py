from __future__ import annotations

from uuid import uuid4

from Core.state import StateStore, now
from Coordination.coordinator import (
    Coordinator,
    ENGINEER_ORDER,
    DOMAIN_ENGINEERS,
    QA_ENGINEERS,
)
from Monitoring.monitor import Monitor
from Recovery.recovery import Recovery
from Verification.verifier import Verifier
from Governance.policy import Policy
from Knowledge.knowledge import Knowledge
from Improvement.improvement import Improvements


class AutonomousIntelligentEngine:
    """Single workflow authority; the connected Agent performs permitted host actions."""

    def __init__(
        self,
        agent,
        state_path,
        max_recovery_attempts=2,
        max_readiness_cycles=3,
        max_correction_rounds=3,
    ):
        if agent is None:
            raise ValueError("A connected AI Agent adapter is required; execution is never simulated.")
        self.agent = agent
        self.store = StateStore(state_path)
        self.coordinator = Coordinator(agent)
        self.monitor = Monitor(agent)
        self.recovery = Recovery(agent, max_recovery_attempts)
        self.verifier = Verifier()
        self.policy = Policy()
        self.knowledge = Knowledge(self.store)
        self.improvements = Improvements()
        self.max_readiness_cycles = max(1, min(int(max_readiness_cycles), 20))
        self.max_correction_rounds = max(0, min(int(max_correction_rounds), 10))
        self._readiness_passed = False

    def _save(self, task, event, details=None):
        task.setdefault("events", []).append(
            {"time": now(), "event": event, "details": details or {}}
        )
        task["updated_at"] = now()
        self.store.save(task)

    def _invoke(self, task, name, operation):
        for attempt in range(self.recovery.max_attempts + 1):
            if self.monitor.health()["healthy"]:
                try:
                    return operation()
                except Exception as exc:
                    error = exc
            else:
                error = RuntimeError("Agent adapter unhealthy or disconnected")
            recovery = self.recovery.attempt(error, attempt + 1)
            task.setdefault("recoveries", []).append(recovery)
            self._save(task, "RECOVERY_ATTEMPT", {"operation": name, **recovery})
            if recovery["status"] != "PASS":
                raise RuntimeError(
                    f"{name} blocked: {recovery.get('reason', recovery.get('recovery_error', str(error)))}"
                ) from error
        raise RuntimeError(f"{name} failed after bounded recovery")

    def _save_readiness(self, record, event, details=None):
        record.setdefault("events", []).append(
            {"time": now(), "event": event, "details": details or {}}
        )
        record["updated_at"] = now()
        self.store.save(record)

    def run_readiness(self, max_cycles=None):
        """Run readiness-only audit/repair/re-audit; never starts product development."""
        cycles_limit = self.max_readiness_cycles if max_cycles is None else max(1, min(int(max_cycles), 20))
        history = []
        record = {
            "task_id": "READY-" + uuid4().hex[:12].upper(),
            "request": "Intelligent System readiness-only audit",
            "status": "IN_PROGRESS",
            "phase": "READINESS_AUDIT",
            "cycles": history,
            "events": [],
            "created_at": now(),
            "updated_at": now(),
        }
        self._save_readiness(record, "READINESS_STARTED", {"max_cycles": cycles_limit})
        for number in range(1, cycles_limit + 1):
            audit = self.monitor.readiness()
            history.append({"cycle": number, "audit": audit})
            self._save_readiness(record, "READINESS_AUDIT_COMPLETED", {"cycle": number, "status": audit["status"], "failed_checks": audit.get("failed_checks", [])})
            if audit["status"] == "PASS":
                self._readiness_passed = True
                record["status"] = "READY"
                record["phase"] = "COMPLETED"
                record["completed_at"] = now()
                self._save_readiness(record, "READINESS_PASSED", {"cycle": number})
                return {
                    "status": "READY",
                    "readiness_task_id": record["task_id"],
                    "readiness": "PASS",
                    "cycles": history,
                    "product_development_started": False,
                    "next_action": "Readiness passed with fresh host evidence. The user task may now enter the normal 25-Engineer workflow.",
                }
            if audit["status"] == "BLOCKED":
                self._readiness_passed = False
                record["status"] = "BLOCKED"
                record["phase"] = "BLOCKED"
                record["blocker"] = audit
                self._save_readiness(record, "READINESS_BLOCKED", {"cycle": number})
                return {
                    "status": "BLOCKED",
                    "readiness_task_id": record["task_id"],
                    "readiness": "NOT_READY",
                    "cycles": history,
                    "product_development_started": False,
                    "next_action": "Restore the unavailable Agent/host capability or provide the exact missing permission, then rerun readiness.",
                }

            repair_method = getattr(self.agent, "repair_readiness", None)
            if not callable(repair_method):
                self._readiness_passed = False
                record["status"] = "NOT_READY"
                record["phase"] = "NEEDS_ATTENTION"
                record["blocker"] = audit
                self._save_readiness(record, "READINESS_REPAIR_UNAVAILABLE", {"cycle": number})
                return {
                    "status": "NOT_READY",
                    "readiness_task_id": record["task_id"],
                    "readiness": "FAIL",
                    "cycles": history,
                    "product_development_started": False,
                    "next_action": "The adapter must implement repair_readiness(issue) for safe framework/tool repairs. Do not claim automatic repair.",
                }

            for issue in audit["failed_checks"]:
                try:
                    repair = repair_method(
                        {
                            "check": issue,
                            "audit": audit,
                            "cycle": number,
                            "scope": "readiness_only",
                        }
                    )
                except Exception as exc:
                    repair = {"status": "BLOCKED", "reason": f"{type(exc).__name__}: {exc}"}
                history[-1].setdefault("repairs", []).append(
                    {"check": issue, "result": repair}
                )
                self._save_readiness(record, "READINESS_REPAIR_ATTEMPT", {"cycle": number, "check": issue, "result": repair})
                if not isinstance(repair, dict) or str(repair.get("status", "")).upper() not in {"PASS", "REPAIRED", "NOT_APPLICABLE"}:
                    record["status"] = "BLOCKED" if isinstance(repair, dict) and str(repair.get("status", "")).upper() == "BLOCKED" else "NOT_READY"
                    record["phase"] = "BLOCKED" if record["status"] == "BLOCKED" else "NEEDS_ATTENTION"
                    record["blocker"] = {"check": issue, "repair": repair}
                    self._save_readiness(record, "READINESS_REPAIR_FAILED", {"cycle": number, "check": issue})
                    return {
                        "status": record["status"],
                        "readiness_task_id": record["task_id"],
                        "readiness": "FAIL",
                        "cycles": history,
                        "product_development_started": False,
                        "next_action": "A readiness repair did not complete. Review the recorded blocker, then resume readiness; do not start product development.",
                    }

        self._readiness_passed = False
        record["status"] = "NOT_READY"
        record["phase"] = "NEEDS_ATTENTION"
        record["completed_at"] = now()
        self._save_readiness(record, "READINESS_CYCLE_LIMIT_REACHED", {"cycles": cycles_limit})
        return {
            "status": "NOT_READY",
            "readiness_task_id": record["task_id"],
            "readiness": "FAIL",
            "cycles": history,
            "product_development_started": False,
            "next_action": "Readiness cycle limit reached. Preserve state, diagnose the remaining checks and resume in a new readiness run. Never report READY while any required check fails.",
        }

    def _run_qa(self, task):
        for round_number in range(self.max_correction_rounds + 1):
            task["phase"] = "QA_AUTOMATION"
            task["qa_automation"] = self._invoke(
                task, "qa_automation", lambda: self.agent.qa_automation(task)
            )
            self._save(task, "QA_AUTOMATION_RESULT", task["qa_automation"])

            task["phase"] = "QA_TESTING"
            task["qa_testing"] = self._invoke(
                task, "qa_testing", lambda: self.agent.qa_testing(task)
            )
            self._save(task, "QA_TESTING_RESULT", task["qa_testing"])

            qa_results = [task["qa_automation"], task["qa_testing"]]
            failed = [
                result for result in qa_results
                if not isinstance(result, dict) or str(result.get("status", "")).upper() != "PASS"
            ]
            if not failed:
                return

            if round_number >= self.max_correction_rounds:
                task.setdefault("unresolved_corrections", []).append(
                    {"round": round_number, "reason": "QA correction round limit reached", "failures": failed}
                )
                return

            correction_method = getattr(self.agent, "assign_correction", None)
            if not callable(correction_method):
                task.setdefault("unresolved_corrections", []).append(
                    {"round": round_number, "reason": "Agent adapter does not implement assign_correction(issue).", "failures": failed}
                )
                return

            issues = []
            for result in failed:
                failed_checks = result.get("failed_checks", []) if isinstance(result, dict) else []
                issues.extend(item for item in failed_checks if isinstance(item, dict))
            if not issues:
                task.setdefault("unresolved_corrections", []).append(
                    {"round": round_number, "reason": "QA failure supplied no owner-routed failed_checks evidence.", "failures": failed}
                )
                return

            task["phase"] = "CORRECTION_LOOP"
            for issue in issues:
                owner = issue.get("owner")
                if owner not in DOMAIN_ENGINEERS and owner not in QA_ENGINEERS:
                    task.setdefault("unresolved_corrections", []).append(
                        {"round": round_number, "issue": issue, "reason": "Correction owner is missing or not registered."}
                    )
                    continue
                correction = self._invoke(
                    task,
                    "assign_correction:" + owner,
                    lambda item=issue: correction_method(item, task),
                )
                task.setdefault("corrections", []).append(
                    {"round": round_number + 1, "owner": owner, "issue": issue, "result": correction}
                )
                if owner in DOMAIN_ENGINEERS and isinstance(correction, dict):
                    existing = next(
                        (item for item in task["domain_results"] if item.get("owner") == owner),
                        None,
                    )
                    if existing is not None and str(correction.get("status", "")).upper() == "PASS":
                        existing.update(correction)
                        existing["owner"] = owner
                        self._save(task, "DOMAIN_CORRECTION_APPLIED", {"owner": owner, "round": round_number + 1})
                if not isinstance(correction, dict) or str(correction.get("status", "")).upper() != "PASS":
                    task.setdefault("unresolved_corrections", []).append(
                        {"round": round_number + 1, "owner": owner, "issue": issue, "reason": "Correction did not return PASS with evidence.", "result": correction}
                    )
                    return
                if not isinstance(correction.get("evidence"), str) or not correction["evidence"].strip():
                    task.setdefault("unresolved_corrections", []).append(
                        {"round": round_number + 1, "owner": owner, "issue": issue, "reason": "Correction evidence is missing."}
                    )
                    return
                if owner in DOMAIN_ENGINEERS and (
                    str(correction.get("self_test_status", "")).upper() != "PASS"
                    or not isinstance(correction.get("self_test_evidence"), str)
                    or not correction["self_test_evidence"].strip()
                ):
                    task.setdefault("unresolved_corrections", []).append(
                        {"round": round_number + 1, "owner": owner, "issue": issue, "reason": "Domain correction requires fresh passing self-test evidence."}
                    )
                    return
            self._save(task, "CORRECTION_ROUND_COMPLETED", {"round": round_number + 1, "issue_count": len(issues)})

    def run_task(self, request, constraints=""):
        if not isinstance(request, str) or not request.strip():
            raise ValueError("Task request cannot be empty.")
        if not self._readiness_passed:
            raise RuntimeError("The readiness-only gate must PASS before product development can start.")
        if not self.monitor.health()["healthy"]:
            raise RuntimeError("Agent disconnected; no work was simulated.")

        task = {
            "task_id": "IS-" + uuid4().hex[:12].upper(),
            "request": request.strip(),
            "constraints": constraints.strip() if isinstance(constraints, str) else "",
            "status": "IN_PROGRESS",
            "phase": "PLANNING",
            "assessments": [],
            "domain_results": [],
            "recoveries": [],
            "corrections": [],
            "unresolved_corrections": [],
            "events": [],
            "created_at": now(),
            "updated_at": now(),
        }
        self.store.save(task)
        try:
            task["phase"] = "ALL_25_ASSESSMENTS"
            self._save(task, "PLAN_CREATED", {"all_25_required": True})
            for name in ENGINEER_ORDER:
                result = self._invoke(
                    task, "assessment:" + name,
                    lambda current=name: self.coordinator.assess_one(current, task),
                )
                task["assessments"].append(result)
                self._save(task, "ENGINEER_ASSESSED", result)

            if any(item["status"] == "BLOCKED" for item in task["assessments"]):
                raise RuntimeError("An Engineer assessment is blocked.")

            task["phase"] = "DOMAIN_IMPLEMENTATION"
            for assessment in task["assessments"]:
                name = assessment["engineer"]
                if name in QA_ENGINEERS or assessment["status"] == "NO CHANGE REQUIRED":
                    continue
                result = self._invoke(
                    task, "domain:" + name,
                    lambda current=name: self.coordinator.execute_one(current, task),
                )
                task["domain_results"].append(result)
                self._save(task, "DOMAIN_ENGINEER_RESULT", result)

            self._run_qa(task)
            task["phase"] = "FINAL_VERIFICATION"
            verification = self.verifier.verify(task)
            task["verification"] = verification
            status = "PASS" if verification["passed"] else (
                "BLOCKED" if verification["missing_assessments"] or verification["missing_domain_work"] else "FAIL"
            )
            task["status"] = status
            task["phase"] = "COMPLETED" if status == "PASS" else "NEEDS_ATTENTION"
            task["final_report"] = {
                "task_id": task["task_id"],
                "status": status,
                "verification": verification,
                "assessment_count": len(task["assessments"]),
                "domain_work_count": len(task["domain_results"]),
                "qa_automation": task.get("qa_automation"),
                "qa_testing": task.get("qa_testing"),
                "corrections": task.get("corrections", []),
                "unresolved_corrections": task.get("unresolved_corrections", []),
                "recoveries": task["recoveries"],
                "generated_at": now(),
            }
            self._save(task, "FINAL_REPORT", {"status": status})
            return task
        except Exception as exc:
            task["status"] = "BLOCKED"
            task["phase"] = "BLOCKED"
            task["blocker"] = {"type": type(exc).__name__, "message": str(exc), "time": now()}
            self._save(task, "TASK_BLOCKED", task["blocker"])
            return task

    def get_task(self, task_id):
        return self.store.get(task_id)
