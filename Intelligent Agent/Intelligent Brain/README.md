# Intelligent Brain

Intelligent Brain is the single persistent workflow controller inside Intelligent Agent. It records Engineer assessments and plans, enforces the 25/25 start gate, validates per-domain implementation clearance, tracks repair ownership, and enforces two independent final QA gates.

## Mandatory workflow

1. Every development task is dispatched to exactly 25 Engineers simultaneously with the same task brief and project context. The fixed roster is 23 Domain Engineers plus QA Automation and QA Testing.
2. Every Engineer submits exactly one decision with a reason:
   - `APPLICABLE` — this domain has implementation work.
   - `REVIEW_ONLY` — review findings and recommendations only; no implementation.
   - `NOT_APPLICABLE` — no relevant work in this domain; a reason is still required.
3. Every APPLICABLE Domain Engineer (first 23 roles) owns and submits its own technical plan with non-empty `planned_files` and `execution_dependencies`. Brain stores the plan; it does not design or rewrite it. QA Engineers assess QA scope during activation and never implement product code.
4. No implementation or clearance is allowed before all 25 assessments are received and validated (25/25 gate).
5. Intelligent Agent coordinates the Engineer-authored plans. It requests per-engineer clearance through `POST /tasks/{task_id}/authorize`. Brain checks 25/25, APPLICABLE status, valid non-cyclic dependencies and planned-file ownership conflicts. A deliverable receives `READY_TO_START` only when its dependencies have PASSed. Otherwise it is `WAITING_DEPENDENCY`. Independent, non-conflicting deliverables can start in parallel.
6. Only APPLICABLE Domain Engineers with `READY_TO_START` may submit implementation progress/results. REVIEW_ONLY and NOT_APPLICABLE Engineers do not implement. The maximum implementation team is 23; the actual team is only the APPLICABLE subset.
7. Each implementing Engineer performs its own domain self-tests and submits evidence-backed PASS. FAIL creates a repair gate owned by that Engineer.
8. After every APPLICABLE Domain Engineer has PASSed, QA Automation runs first, then QA Testing independently. Both QA stages require separate evidence-backed PASS.
9. A QA FAIL requires an APPLICABLE Domain Engineer as `defect_owner`; Brain routes repair to that owner and resets both QA approvals. After repair and self-test, both QA stages run again.
10. `TASK_PASS` is reached only after both independent QA stages PASS.

## Status colors

These are stable status metadata for CLI/API clients to render consistently:
- `APPLICABLE`: green
- `REVIEW_ONLY`: blue
- `NOT_APPLICABLE`: grey
- `WAITING_DEPENDENCY` / `BLOCKED`: yellow
- `READY_TO_START` / `PASS`: green
- `FAIL` / `REPAIR_REQUIRED`: red

## Evidence contract

Engineer and QA PASS/FAIL require a JSON object with:
- `summary`: non-empty result summary.
- `commands`: actual commands executed.
- `exit_code`: integer 0.
- `checks`: non-empty list of objects with name and status PASS.
- `artifacts`: non-empty list of actual log/report/output paths or URLs.

Brain validates evidence structure and workflow state. It cannot inspect the IDE host filesystem or cryptographically prove artifacts are genuine. The connected IDE AI Agent must submit truthful execution evidence; never fabricate PASS.

## API

Start from repository root:

    python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"
    python "Intelligent Agent/Intelligent Brain/server.py"

Default API: `http://127.0.0.1:8765`

- `GET /health` — service health and roster.
- `POST /tasks` — create a task and receive 25 simultaneous assessment dispatches.
- `POST /tasks/{task_id}/assessments` — submit decision, reason, scope, findings, risks, recommendations and (for APPLICABLE Domain Engineers) `technical_plan`.
- `POST /tasks/{task_id}/authorize` — request one Domain Engineer's `READY_TO_START` clearance after plan coordination.
- `POST /tasks/{task_id}/engineer-results` — submit implementation progress/PASS/FAIL.
- `POST /tasks/{task_id}/qa-results` — submit QA PASS/FAIL.
- `GET /tasks/{task_id}` — read persistent task state.
- `GET /tasks/{task_id}/report` — get the structured Task Final Report.

Assessment example:

    {
      "engineer": "Backend Engineer",
      "decision": "APPLICABLE",
      "reason": "The task requires a backend endpoint.",
      "scope": "Implement the endpoint in the backend domain.",
      "technical_plan": {
        "planned_files": ["Backend/api.py"],
        "execution_dependencies": []
      }
    }

A dependency is a Domain Engineer name. The dependent deliverable remains WAITING_DEPENDENCY until every named prerequisite reports PASS. Planned-file overlaps are rejected so there is one writer per file.

## CLI

    python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" start --task "Describe task"
    python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" status --task-id TASK_ID
    python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" authorize --task-id TASK_ID --engineer "Backend Engineer"

For CLI assessment submissions, `--technical-plan` accepts the plan object as JSON text. Result submissions accept evidence as JSON text.

## Execution boundary

Brain creates dispatch instructions, persists decisions/plans/results and enforces workflow gates. It does not start 25 LLM sessions or edit product code. Tool installation is a dedicated Brain-owned operation: an Engineer or IDE AI Agent requests a pinned Python package, Brain validates the request and installs it into the shared `Intelligent Agent/Tools/Installed/<tool-id>/` directory using an isolated pip target. The connected IDE AI Agent still performs parallel Engineer dispatch, scoped implementation, ordinary project commands and tests. MCP Server remains a thin connection gateway and contains no orchestration logic.

## QA responsibilities

- QA Automation Engineer: independent final automated test execution and evidence.
- QA Testing Engineer: independent final manual/application, functional and acceptance verification.
- Both participate in the initial 25/25 assessment, then run their separate final QA stages in that order.

Never claim live execution, PASS or completion without actual evidence. Do not modify repository-root `AGENTS.md`.


## READINESS_ONLY dispatcher

The runtime implements `--readiness-plan`, `--readiness-next`, `--readiness-status` and `--record-runtime-check`. A readiness plan is persisted separately from development tasks. It returns one action at a time, retains every evidence attempt, and refuses READY while any check is pending, failed or blocked.

The connected IDE AI Agent executes the action and records real evidence through MCP tool `record_runtime_check`. The Engineer activation check cannot PASS unless evidence contains exactly one ACTIVATED report for each of the 25 canonical Engineers. NOT_APPLICABLE requires a concrete discovery_basis. The dispatcher never launches LLM sessions or runs host commands itself.


## Central Tools library

The single shared tool store is `Intelligent Agent/Tools/`. Any Engineer or connected AI Agent that needs a missing Python package requests it through MCP tool `request_tool`. The request must include a lowercase tool ID, exact PyPI package name, pinned version, authorized requester and task-specific reason. Intelligent Brain then performs the installation itself into `Tools/Installed/<tool-id>/`, writes the tool manifest and updates `Tools/Registry.json`. No Engineer-local tool folders or duplicate private installations are allowed for managed tools.

Installation is isolated per tool, uses a pinned package version, wheel-only pip resolution (no source builds), a 300-second timeout and a staging directory. A failed install is retained as `INSTALL_FAILED` with output evidence and can be retried through `retry_tool_install`. Installed tools still require a real version/invocation verification before an Agent claims they are usable. This initial installer supports Python packages from PyPI; arbitrary EXE installers, desktop applications, browser extensions and untrusted URLs are not silently executed or treated as supported.
