import json

from .models import *
from .core import GovernancePolicy, normalize_task
from .coordination import collect_assessments, build_plan, execution_waves
from .execution import dispatch
from .verification import validate_execution_result
from .qa import run_final_qa
from .observation import record_event
from .monitoring import update_status
from .self_evaluation import inspect_system


class IntelligentEngine:
    """Single coordinator for evaluation, planning, execution, recovery and QA."""

    def __init__(self, policy=None):
        self.policy = policy or GovernancePolicy()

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
        if gateway is None:
            result.status = TaskStatus.BLOCKED
            result.blockers.append("No connected AgentGateway.")
            return result

        try:
            # The connected IDE agent performs workspace inspection; the Engine
            # validates the report and routes findings through the normal 25-role
            # workflow. No second Engine or hidden background process is created.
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

            result.assessments = collect_assessments(gateway, request)
            result.plan = build_plan(result.assessments)
            waves = execution_waves(result.plan)
            update_status(result, TaskStatus.PLANNED)
            record_event(
                result,
                "PLAN_CREATED",
                {"items": len(result.plan), "waves": len(waves)},
            )
            update_status(result, TaskStatus.EXECUTING)

            for wave in waves:
                for item in wave:
                    output = dispatch(gateway, item, request)
                    validate_execution_result(output, item.item_id)
                    result.execution.append(output)
                    record_event(
                        result,
                        "WORK_ITEM_COMPLETED",
                        {"item_id": item.item_id, "owner": item.owner},
                    )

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
                return result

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

        return result
