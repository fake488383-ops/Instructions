# New Framework - Agent Operating Rules

## Authority
This is the active framework for this repository. Read this file before starting work. Configuration is in `config/framework.json`; orchestration entry point is `agent_controller.py`.

## Execution model
- The active coding agent (for example OpenCode) performs analysis, code edits, and tool calls through its own native capabilities.
- This framework provides deterministic task state, runtime/configuration checks, test execution, completion gates, and reports.
- Do not claim that the Python controller launches or dispatches an AI agent. No private session API, undocumented endpoint, or fabricated adapter is allowed.
- If the host's native tools are unavailable, stop and report BLOCKED with the exact missing capability.

## Required workflow
1. Run `python "New Framework/agent_controller.py" check` from the project root.
2. Read the user's request, inspect the relevant code, and make a focused plan. Activate only the domain expertise relevant to the task; do not invent engineer identities or dispatch.
3. Create a tracked task:
   `python "New Framework/agent_controller.py" start --task "Short task description"`
4. Make changes using the host's native tools. Keep edits within the user's requested scope.
5. Run:
   `python "New Framework/agent_controller.py" verify --task-id TASK_ID`
   The controller runs framework self-tests and configured or safely auto-detected project tests. If project tests are absent, status is NOT CONFIGURED, not PASS.
6. Fix failures and rerun verification. Do not suppress errors or warnings to manufacture a pass.
7. Finish only after verification status is PASS:
   `python "New Framework/agent_controller.py" finish --task-id TASK_ID`
8. Generate the evidence-based report:
   `python "New Framework/agent_controller.py" report --task-id TASK_ID`

## Quality gates
- A task cannot be marked complete unless verification is PASS.
- Distinguish framework self-test results from project test results.
- Preserve exact command, exit code, duration, and concise output for executed tests.
- Report missing test configuration as NOT CONFIGURED; unavailable runtime/tooling as BLOCKED; unexecuted checks as NOT VERIFIED.
- Never claim a GUI application launched, an EXE ran, or a UI was visually checked unless that action was actually performed.
- Do not modify archived files in `Old Framework/`.
- Do not create duplicate root-level framework folders or files.
