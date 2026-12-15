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
    """Single coordinator for evaluation, planning, execution, recovery and QA."""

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
            result.blockers.append(f"Task history persistence failed: {type(error).__name__}: {error}")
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
        """Run a complete autonomous maintenance cycle through this same Engine."""
        request = TaskRequest(
            prompt=(
                "Perform a comprehensive autonomous evaluation and improvement "
                "of the entire Intelligent System, including the Intelligent Engine "
                "itself. Discover deficiencies without waiting for Owner instructions. "
                "Have the canonical 25 Engineers assess their own domains, implement "
                "necessary improvements, and complete both QA stages. Keep one "
                "Intelligent Engine; add capabilities as internal modules, not as "
                "separate competing Engines."
            ),
            workspace=workspace,
            constraints=(
                "Preserve the canonical 25 Engineer names and order.",
                "Keep all project files and generated artifacts under Intelligent System/.",
                "Keep shared tools flat under Tool Manager/Tools/.",
                "Respect enforced workspace, security, and host permission boundaries.",
                "Do not claim unperformed work or unverified capabilities.",
            ),
            acceptance_criteria=(
                "All 25 Engineers assessed in canonical order.",
                "Required improvements have implementation evidence.",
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
                record_event(
                    result,
                    "SYSTEM_SELF_EVALUATED",
                    {
                        "status": evaluation["status"],
                        "finding_count": len(findings),
                        "evidence": evaluation["evidence"],
                    },
                )
                if findings:
                    enriched_prompt = (
                        request.prompt
                        + "\n\nAutonomous system-evaluation findings (review "
                        "ownership and decide/implement domain-relevant fixes):\n"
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
                record_event(
                    result,
                    "SYSTEM_SELF_EVALUATION_UNAVAILABLE",
                    {
                        "reason": (
                            "AgentGateway does not expose evaluate_system; "
                            "workspace-wide self-evaluation was not performed."
                        )
                    },
                )

            record_event(result, "ALL_25_ENGINEERS_ACTIVATION_STARTED", {"roles": 25})
            result.assessments = collect_assessments(gateway, request)
            record_event(result, "ALL_25_ENGINEERS_ACTIVATED", {"assessed_roles": len(result.assessments)})
            result.plan = build_plan(result.assessments)
            waves = execution_waves(result.plan)
            update_status(result, TaskStatus.PLANNED)
            record_event(
                result,
                "PLAN_CREATED",
                {"items": len(result.plan), "waves": len(waves)},
            )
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
                            on_retry=lambda info: None,
                        )
                        return item, output, None
                    except Exception as failure:
                        recovery = recover_failure(gateway, item, request, failure)
                        if recovery["status"] != "RECOVERED":
                            return item, None, failure
                        output = retry_operation(
                            lambda: dispatch(gateway, item, request),
                            max_retries=1,
                            retry_delay=self.policy.retry_delay_seconds,
                            on_retry=lambda info: None,
                        )
                        return item, output, recovery

                with ThreadPoolExecutor(
                    max_workers=max(1, len(wave)),
                    thread_name_prefix=f"engineer-wave-{wave_index}",
                ) as pool:
                    wave_results = list(pool.map(execute_item, wave))

                # Persist results and monitoring events on the coordinator thread.
                for item, output, recovery in wave_results:
                    if recovery is not None and output is None:
                        raise recovery
                    if recovery is not None:
                        record_event(result, "FAILURE_RECOVERED", {
                            "item_id": item.item_id,
                            "evidence": recovery["evidence"],
                        })
                    validate_execution_result(output, item.item_id)
                    result.execution.append(output)
                    record_event(
                        result,
                        "WORK_ITEM_COMPLETED",
                        {"item_id": item.item_id, "owner": item.owner},
                    )
                record_event(result, "EXECUTION_WAVE_COMPLETED", {
                    "wave": wave_index,
                    "completed_work_items": len(wave_results),
                })

            update_status(result, TaskStatus.QA)
            result.qa = run_final_qa(gateway, request, result.execution)
            if len(result.qa) != 2 or any(
                item.get("status", "").upper() != "PASS" for item in result.qa
            ):
                statuses = {
                    str(item.get("status", "")).upper() for item in result.qa
                }
                final_status = (
                    TaskStatus.FAIL if "FAIL" in statuses else TaskStatus.BLOCKED
                )
                update_status(result, final_status)
                result.blockers.append(
                    "Final QA did not fully pass with required evidence."
                )
                return self._persist_result(result)

            if not result.execution and any(
                assessment.outcome.upper()
                in {"ACTION", "IMPLEMENT", "CHANGE_REQUIRED"}
                for assessment in result.assessments
            ):
                raise ValueError(
                    "Implementation requested without execution evidence."
                )

            update_status(result, TaskStatus.PASS)
            result.summary = (
                "All 25 assessments, execution evidence, and both "
                "evidence-validated QA stages passed."
            )
        except Exception as error:
            update_status(result, TaskStatus.BLOCKED)
            result.blockers.append(f"{type(error).__name__}: {error}")
            record_event(result, "TASK_BLOCKED", {"reason": str(error)})

        return self._persist_result(result)
