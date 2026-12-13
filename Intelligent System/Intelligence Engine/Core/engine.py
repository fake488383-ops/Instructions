"""Adapter-free Intelligence Engine runtime.

The runtime owns task state and planning. Kilo Code connects directly through
MCP, performs host actions, and submits execution/QA evidence to this runtime.
No host adapter, callback protocol, or simulated execution is used here.
"""
from __future__ import annotations

from uuid import uuid4
from typing import Any

from Core.state import StateStore, now
from Coordination.coordinator import Coordinator, DOMAIN_ENGINEERS, QA_ENGINEERS


class AutonomousIntelligentEngine:
    """Persistent task planner and evidence gate; Kilo Code is the executor."""

    def __init__(self, state_path, max_parallel: int = 4):
        self.store = StateStore(state_path)
        self.coordinator = Coordinator(max_parallel=max_parallel)

    def _save(self, task: dict[str, Any], event: str, details: dict[str, Any] | None = None):
        task.setdefault("events", []).append({
            "time": now(), "event": event, "details": details or {}
        })
        task["updated_at"] = now()
        self.store.save(task)

    def create_task(self, request: str, constraints: str = "") -> dict[str, Any]:
        if not isinstance(request, str) or not request.strip():
            raise ValueError("Task request cannot be empty.")
        task = {
            "task_id": "IS-" + uuid4().hex[:12].upper(),
            "request": request.strip(),
            "constraints": constraints.strip() if isinstance(constraints, str) else "",
            "status": "IN_PROGRESS",
            "phase": "DOMAIN_ASSESSMENT",
            "assessments": [],
            "work_packages": [],
            "qa_results": [],
            "events": [],
            "created_at": now(),
            "updated_at": now(),
        }
        self._save(task, "TASK_CREATED")
        return task

    def record_assessments(self, task_id: str, assessments: list[dict[str, Any]]) -> dict[str, Any]:
        task = self.store.get(task_id)
        if task is None:
            raise ValueError("Task not found.")
        validated = self.coordinator.validate_assessments(assessments)
        packages = self.coordinator.build_work_packages(validated)
        task["assessments"] = validated
        task["work_packages"] = packages
        task["phase"] = "DOMAIN_EXECUTION" if packages else "INTEGRATION"
        task["status"] = "IN_PROGRESS"
        self._save(task, "DOMAIN_ASSESSMENTS_RECORDED", {
            "assessment_count": len(validated),
            "work_package_count": len(packages),
            "blocked_assessments": [
                row["engineer"] for row in validated if row["status"] == "BLOCKED"
            ],
        })
        return task

    def next_batch(
        self,
        task_id: str,
        completed_package_ids: list[str] | None = None,
        running_package_ids: list[str] | None = None,
    ) -> dict[str, Any]:
        task = self.store.get(task_id)
        if task is None:
            raise ValueError("Task not found.")
        batch = self.coordinator.next_execution_batch(
            task.get("work_packages", []),
            completed=completed_package_ids or [],
            running=running_package_ids or [],
        )
        return {
            "task_id": task_id,
            "status": "BATCH_READY" if batch else "NO_CURRENTLY_READY_PACKAGE",
            "dispatch_owner": "Kilo Code",
            "dispatch_mode": "PARALLEL" if len(batch) > 1 else ("SINGLE" if batch else "NONE"),
            "max_parallel": self.coordinator.max_parallel,
            "ready_packages": batch,
            "execution_started": False,
        }

    def record_execution(self, task_id: str, package_id: str, result: dict[str, Any]) -> dict[str, Any]:
        task = self.store.get(task_id)
        if task is None:
            raise ValueError("Task not found.")
        package = next((p for p in task.get("work_packages", []) if p["package_id"] == package_id), None)
        if package is None:
            raise ValueError("Unknown work package.")
        if not isinstance(result, dict):
            raise TypeError("Execution result must be an object.")
        status = str(result.get("status", "")).upper()
        if status not in {"PASS", "FAIL", "BLOCKED"}:
            raise ValueError("Execution status must be PASS, FAIL or BLOCKED.")
        evidence = result.get("evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            raise ValueError("Execution result requires fresh evidence.")
        if status == "PASS":
            if str(result.get("self_test_status", "")).upper() != "PASS":
                raise ValueError("PASS requires the owner's basic self-test to PASS.")
            self_test_evidence = result.get("self_test_evidence")
            if not isinstance(self_test_evidence, str) or not self_test_evidence.strip():
                raise ValueError("PASS requires fresh self-test evidence.")
        package["status"] = "DONE" if status == "PASS" else status
        package["result"] = result
        package["completed_at"] = now()
        task["phase"] = "INTEGRATION" if all(
            p["status"] == "DONE" for p in task["work_packages"]
        ) else "DOMAIN_EXECUTION"
        self._save(task, "WORK_PACKAGE_RESULT_RECORDED", {
            "package_id": package_id, "owner": package["owner"], "status": status
        })
        return package

    def record_qa(self, task_id: str, engineer: str, result: dict[str, Any]) -> dict[str, Any]:
        task = self.store.get(task_id)
        if task is None:
            raise ValueError("Task not found.")
        if engineer not in QA_ENGINEERS:
            raise ValueError("Only the two registered QA Engineers can submit QA results.")
        if not isinstance(result, dict) or str(result.get("status", "")).upper() not in {"PASS", "FAIL", "BLOCKED"}:
            raise ValueError("QA result must be an object with PASS, FAIL or BLOCKED status.")
        evidence = result.get("evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            raise ValueError("QA result requires fresh evidence.")
        if any(p["status"] != "DONE" for p in task.get("work_packages", [])):
            raise ValueError("Final QA cannot start until all domain work packages are complete.")
        existing = {row["engineer"] for row in task.get("qa_results", [])}
        if engineer == QA_ENGINEERS[0] and existing:
            raise ValueError("QA Automation must be the first final QA stage.")
        if engineer == QA_ENGINEERS[1]:
            automation = next((r for r in task.get("qa_results", []) if r["engineer"] == QA_ENGINEERS[0]), None)
            if automation is None or automation["status"] != "PASS":
                raise ValueError("QA Testing can start only after QA Automation passes.")
        if engineer in existing:
            raise ValueError(f"{engineer} has already submitted its final QA result.")
        row = {"engineer": engineer, "status": str(result["status"]).upper(),
               "evidence": evidence.strip(), "result": result, "recorded_at": now()}
        task.setdefault("qa_results", []).append(row)
        task["phase"] = "FINAL_REPORT" if engineer == QA_ENGINEERS[1] else "QA_TESTING"
        self._save(task, "QA_RESULT_RECORDED", row)
        return row

    def finalize(self, task_id: str) -> dict[str, Any]:
        task = self.store.get(task_id)
        if task is None:
            raise ValueError("Task not found.")
        packages = task.get("work_packages", [])
        assessments = task.get("assessments", [])
        qa = {row["engineer"]: row for row in task.get("qa_results", [])}
        if any(row["status"] == "BLOCKED" for row in assessments) or any(p["status"] == "BLOCKED" for p in packages) or any(row["status"] == "BLOCKED" for row in qa.values()):
            status = "BLOCKED"
        elif any(p["status"] == "FAIL" for p in packages) or any(row["status"] == "FAIL" for row in qa.values()):
            status = "FAIL"
        elif (
            len(assessments) != len(DOMAIN_ENGINEERS)
            or any(p["status"] != "DONE" for p in packages)
            or any(name not in qa or qa[name]["status"] != "PASS" for name in QA_ENGINEERS)
        ):
            status = "IN_PROGRESS"
        else:
            status = "PASS"
        task["status"] = status
        task["phase"] = "COMPLETED" if status in {"PASS", "FAIL", "BLOCKED"} else task.get("phase")
        task["final_status"] = status
        self._save(task, "FINAL_STATUS_EVALUATED", {"status": status})
        return task

    def get_task(self, task_id: str) -> dict[str, Any] | None:
        return self.store.get(task_id)
