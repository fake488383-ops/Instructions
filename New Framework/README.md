# New Framework

A small, evidence-first workflow for coding agents. It replaces the old multi-engine orchestration as the active workflow while preserving the old implementation under `Old Framework/`.

## Components

- `agent_controller.py` - command-line entry point and completion gate.
- `agent_runtime/runtime_manager.py` - validates Python, project root, framework files, configuration, and runtime state directory.
- `development/development_engine.py` - persistent task lifecycle and verification evidence.
- `testing/test_manager.py` - framework self-tests plus configured or safely detected project tests.
- `reports/report_manager.py` - Markdown and JSON evidence reports.
- `config/framework.json` - host model, test policy, timeouts, and retention settings.
- `tests/` - framework regression tests.
- `Reports/` - generated task reports (created when requested).
- `.runtime/` - generated task state (created at runtime; ignored by Git).

## Requirements

- Python 3.10 or newer.
- No third-party Python packages are required.
- The AI coding agent must use its own native tools for code editing and execution. This framework does not pretend to dispatch an AI session.

## Commands

Run from the target project root:

```powershell
python "New Framework/agent_controller.py" check
python "New Framework/agent_controller.py" start --task "Describe the requested change"
python "New Framework/agent_controller.py" verify --task-id TASK_ID
python "New Framework/agent_controller.py" finish --task-id TASK_ID
python "New Framework/agent_controller.py" report --task-id TASK_ID
```

Replace `TASK_ID` with the ID returned by `start`. A task cannot be finished until verification is PASS. If no project test command can be safely detected or configured, verification is NOT CONFIGURED and completion remains blocked.

## Configure project tests

Edit `config/framework.json` and add commands as argument arrays (not shell strings), for example:

```json
"project_test_commands": [
  ["python", "-m", "unittest", "discover", "-s", "tests"]
]
```

Commands run with the project root as their working directory and the configured timeout. Only add commands that are appropriate for the actual project.
