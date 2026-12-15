import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .models import *
from .Core import GovernancePolicy, normalize_task
from .Coordination import collect_assessments, build_plan, execution_waves
from .Execution import dispatch
from .Verification import validate_execution_result
from .QualityAssurance import run_final_qa
from .Observation import record_event
from .Monitoring import update_status
from .self_evaluation import inspect_system
from .Recovery import recover_failure, retry_operation
from .Knowledge import KnowledgeStore


class IntelligentEngine:
    """Central planner, governance coordinator, monitor and QA gate.

    Domain implementation is delegated to the connected AgentGateway. The
    Engine never treats a missing gateway or missing evidence as successful work.
    """

    def __init__(self, policy=None, knowledge_store=None):
        self.policy = policy or GovernancePolicy()
        runtime_history = Path(__file__).resolve().parent / "Runtime" / "task-history.json"
        self.knowledge_store = knowledge_store or KnowledgeStore(runtime_history)

    def _persist_result(self, result):
        try:
            self.knowledge_store.append({
                "task_id": result.task_id,
                "status": result.status.value,
                "summary": result.summary,
                "blockers": list(result.blockers),
                "events": list(result.events),
                "execution_count": len(result.execution),
                "qa": list(result.qa),
            })
        except Exception as error:
            result.blockers.append(
                f"Task history persistence failed: {type(error).__name__}: {error}"
            )
            record_event(result, "PERSISTENCE_FAILED", {"reason": str(error)})
            if result.status == TaskStatus.PASS:
                update_status(result, TaskStatus.BLOCKED)
        return result

    @classmethod
    def from_config(cls, path=None):
        return cls(GovernancePolicy.from_file(path))

    def prepare(self, request):
        result = TaskResult(
            request.task_id,
            TaskStatus.PREPARED,
            summary="Task normalized; no agent execution occurred.",
        )
        record_event(result, "TASK_PREPARED", normalize_task(request))
        return result

    def evaluate_and_improve(self, workspace, gateway):
        """Run a bounded maintenance task through the normal Engineer workflow."""
        request = TaskRequest(
            prompt=(
                "Evaluate the Intelligent System and its Intelligent Engine. "
                "Have the canonical 25 Engineers assess their own domains, "
                "implement justified improvements, and complete both QA stages. "
                "Keep one Intelligent Engine; extend it with internal modules."
            ),
            workspace=workspace,
            constraints=(
                "Preserve the canonical 25 Engineer names and order.",
                "Keep project files and generated artifacts under Intelligent System/.",
                "Use the central Tool Manager for shared tools.",
                "Respect workspace, security, and host permission boundaries.",
                "Do not claim unperformed work or unverified capabilities.",
            ),
            acceptance_criteria=(
                "All 25 Engineers assessed in canonical order.",
                "Every required change has implementation evidence.",
                "QA Automation Engineer and QA Testing Engineer both pass with evidence.",
            ),
        )
        return self.run(request, gateway)

    def run(self, request, gateway):
        result = TaskResult(request.task_id, TaskStatus.ASSESSING)
        if callable(getattr(gateway, "get", None)):
            gateway = gateway.get()
        if gateway is None:
            result.status = TaskStatus.BLOCKED
            result.blockers.append("No connected AgentGateway.")
            return self._persist_result(result)

        try:
            if callable(getattr(gateway, "evaluate_system", None)):
                evaluation = inspect_system(gateway, request.workspace)
                findings = evaluation["findings"]
                record_event(result, "SYSTEM_SELF_EVALUATED", {
                    "status": evaluation["status"],
                    "finding_count": len(findings),
                    "evidence": evaluation["evidence"],
                })
                if findings:
                    enriched_prompt = (
                        request.prompt
                        + "\n\nEvidence-backed system findings; each Engineer must "
                        "review only its own domain and decide/implement justified fixes:\n"
                        + json.dumps(findings, ensure_ascii=False, sort_keys=True)
                    )
                    request = TaskRequest(
                        prompt=enriched_prompt,
                        workspace=request.workspace,
                        constraints=request.constraints,
                        acceptance_criteria=request.acceptance_criteria,
                        task_id=request.task_id,
                    )
            else:
                record_event(result, "SYSTEM_SELF_EVALUATION_UNAVAILABLE", {
                    "reason": "AgentGateway does not expose evaluate_system; "
                              "workspace-wide self-evaluation was not performed."
                })

            record_event(result, "ALL_25_ENGINEERS_ACTIVATION_STARTED", {"roles": 25})
            result.assessments = collect_assessments(gateway, request)
            record_event(result, "ALL_25_ENGINEERS_ACTIVATED", {
                "assessed_roles": len(result.assessments)
            })

            result.plan = build_plan(result.assessments)
            waves = execution_waves(result.plan)
            update_status(result, TaskStatus.PLANNED)
            record_event(result, "PLAN_CREATED", {
                "items": len(result.plan),
                "waves": len(waves),
            })
            update_status(result, TaskStatus.EXECUTING)

            for wave_index, wave in enumerate(waves, 1):
                record_event(result, "EXECUTION_WAVE_STARTED", {
                    "wave": wave_index,
                    "concurrent_work_items": len(wave),
                })

                def execute_item(item):
                    try:
                        output = retry_operation(
                            lambda: dispatch(gateway, item, request),
                            max_retries=self.policy.max_retries,
                            retry_delay=self.policy.retry_delay_seconds,
                        )
                        return item, output, None
                    except (PermissionError, ValueError, TypeError) as failure:
                        return item, None, {
                            "status": "BLOCKED",
                            "reason": f"{type(failure).__name__}: {failure}",
                        }
                    except Exception as failure:
                        recovery = recover_failure(gateway, item, request, failure)
                        if recovery.get("status") != "RECOVERED":
                            return item, None, recovery
                        try:
                            output = retry_operation(
                                lambda: dispatch(gateway, item, request),
                                max_retries=1,
                                retry_delay=self.policy.retry_delay_seconds,
                            )
                            return item, output, recovery
                        except Exception as retry_failure:
                            return item, None, {
                                "status": "BLOCKED",
                                "reason": f"Recovery retry failed: "
                                          f"{type(retry_failure).__name__}: {retry_failure}",
                                "recovery_evidence": recovery.get("evidence", []),
                            }

                with ThreadPoolExecutor(
                    max_workers=max(1, len(wave)),
                    thread_name_prefix=f"engineer-wave-{wave_index}",
                ) as pool:
                    wave_results = list(pool.map(execute_item, wave))

                # Only the coordinator thread mutates the shared task result.
                for item, output, recovery in wave_results:
                    if output is None:
                        reason = recovery.get("reason", recovery.get("status", "Unknown failure"))
                        raise RuntimeError(
                            f"Work item {item.item_id} ({item.owner}) did not complete: {reason}"
                        )
                    if recovery is not None:
                        record_event(result, "FAILURE_RECOVERED", {
                            "item_id": item.item_id,
                            "evidence": recovery.get("evidence", []),
                        })
                    validate_execution_result(output, item.item_id)
                    result.execution.append(output)
                    record_event(result, "WORK_ITEM_COMPLETED", {
                        "item_id": item.item_id,
                        "owner": item.owner,
                    })

                record_event(result, "EXECUTION_WAVE_COMPLETED", {
                    "wave": wave_index,
                    "completed_work_items": len(wave_results),
                })

            update_status(result, TaskStatus.QA)
            result.qa = run_final_qa(gateway, request, result.execution)
            if len(result.qa) != len(self.policy.qa_order) or any(
                item.get("status", "").upper() != "PASS" for item in result.qa
            ):
                statuses = {str(item.get("status", "")).upper() for item in result.qa}
                final_status = TaskStatus.FAIL if "FAIL" in statuses else TaskStatus.BLOCKED
                update_status(result, final_status)
                result.blockers.append(
                    "Final QA did not fully pass in the required order with role-specific evidence."
                )
                return self._persist_result(result)

            if not result.execution and any(
                assessment.outcome.upper()
                in {"ACTION", "IMPLEMENT", "CHANGE_REQUIRED"}
                for assessment in result.assessments
            ):
                raise ValueError("Implementation was requested but no execution evidence exists.")

            update_status(result, TaskStatus.PASS)
            result.summary = (
                "All 25 assessments, execution evidence, and both evidence-validated "
                "QA stages passed."
            )
        except Exception as error:
            update_status(result, TaskStatus.BLOCKED)
            result.blockers.append(f"{type(error).__name__}: {error}")
            record_event(result, "TASK_BLOCKED", {"reason": str(error)})

        return self._persist_result(result)
