# QA Automation Engineer

## Folder ownership
Is folder mein sirf QA Automation Engineer ke role-specific documents, Python automation, tests, configuration aur generated reports rahenge.

## Files
- `ENGINEER.md` — role charter, authority boundaries aur autonomous domain responsibility.
- `WORKFLOW.md` — automation lifecycle.
- `config/quality-gate-default.json` — default quality gate policy.
- `scripts/test_runner.py` — 35 Engineer inventory + unit test quality gate.
- `scripts/run_selftest.py` — self-test entry point.
- `scripts/task_orchestrator.py` — Phase 1–5 task planning and candidate Engineer selection.
- `scripts/project_discovery.py` — read-only repository discovery.
- `scripts/impact_analysis.py` — read-only Git changed-file impact mapping.
- `scripts/risk_planner.py` — explainable risk prompts.
- `scripts/evidence_report.py` — evidence-based machine-readable reports.
- `tests/` — automated unit tests for these tools.
- `reports/` — generated evidence destination.

## Run
- `python "Engineers/QA Automation Engineer/scripts/test_runner.py"`
- `python "Engineers/QA Automation Engineer/scripts/task_orchestrator.py" "Task description"`

Testing/QA framework is owned by the existing QA roles. This folder does not create a 36th Engineer or a separate root Testing Engine.

- `tests/test_defect_lifecycle.py` — automated checks for QA defect lifecycle transitions.
