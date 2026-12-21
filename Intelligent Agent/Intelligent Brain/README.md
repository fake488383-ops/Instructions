# Intelligent Brain

Intelligent Brain is the single workflow controller inside Intelligent Agent. It persists task state and enforces the 25-Engineer assessment gate, domain execution gates, repair routing and two independent final QA gates.

## Mandatory workflow

1. Every task is dispatched for independent assessment to exactly 25 Engineers, including both QA Engineers.
2. Each Engineer submits exactly one ACCEPT/REJECT with a reason. ACCEPT requires exact in-domain scope; findings, risks, dependencies and recommendations are stored in the assessment. No implementation before 25/25.
3. If all 25 REJECT, status is BLOCKED_NO_APPLICABLE_ENGINEER.
4. Only ACCEPTed domain Engineers among the first 23 may implement. REJECTed Engineers and QA Engineers cannot submit implementation results.
5. Each implementing Engineer owns its domain implementation, tests, correction and evidence-backed PASS.
6. FAIL enters REPAIR_REQUIRED and assigns one ACCEPTed domain Engineer. Only that repair owner may close the repair.
7. Every repair invalidates both earlier QA approvals. After all accepted domain Engineers PASS, QA Automation runs first, then QA Testing independently.
8. TASK_PASS requires both separate QA PASS results with structured evidence.

## Evidence contract

Engineer and QA PASS/FAIL require a JSON object with:
- summary: non-empty result summary.
- commands: actual commands executed.
- exit_code: integer 0.
- checks: non-empty list of objects with name and status PASS.
- artifacts: non-empty list of actual log/report/output paths or URLs.

The Brain validates structure and workflow state, but cannot inspect the IDE host filesystem or cryptographically prove submitted artifacts are genuine. The connected IDE AI Agent must submit truthful execution evidence; never fabricate PASS.

## Start the API

From repository root:
    python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"
    python "Intelligent Agent/Intelligent Brain/server.py"

Default API is http://127.0.0.1:8765. Health endpoint: GET /health.
Create task: POST /tasks with task and optional project_root.
Submit assessments: POST /tasks/{task_id}/assessments.
Submit domain results: POST /tasks/{task_id}/engineer-results.
Submit QA results: POST /tasks/{task_id}/qa-results.
Read task state: GET /tasks/{task_id}.
Get the Task Final Report: GET /tasks/{task_id}/report (also exposed as MCP tool get_task_report).

QA Automation must PASS before QA Testing can submit. QA FAIL requires defect_owner to identify an ACCEPTed domain Engineer.

## CLI

    python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" start --task "Describe task"
    python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" status --task-id TASK_ID

For CLI result submissions, --evidence accepts the evidence object as JSON text.

## Reliability and security

- SQLite WAL, 20-second busy timeout and serialized write transactions.
- Runtime database stays inside Intelligent Brain/Runtime.
- API binds to loopback by default. A non-loopback bind requires INTELLIGENT_BRAIN_API_TOKEN and Bearer token authentication; set the same token for the MCP gateway so it can authenticate.
- Request body size is limited; malformed JSON is rejected.
- HTTP server delegates all workflow rules to Runtime/Brain.py.

## Execution boundary

Brain creates dispatch instructions, persists results and enforces gates. It does not start 25 LLM sessions, edit product code, run shell commands or install tools. The connected IDE AI Agent performs actual host-side parallel dispatch, scoped implementation, commands and tests, then submits results. MCP Server remains a thin gateway and contains no orchestration logic.

## QA responsibilities

- QA Automation Engineer: final automated test execution and evidence.
- QA Testing Engineer: separate independent functional, exploratory, edge-case and acceptance verification.
- Both participate in the initial 25/25 assessment and retain separate final QA gates.

Do not modify repository-root AGENTS.md.
