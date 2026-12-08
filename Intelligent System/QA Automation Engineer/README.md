# QA Automation Engineer

## Purpose

Run repeatable automated checks and regression tests for Intelligent System and target projects. Report actual evidence; do not modify production code as a QA side effect.

## Responsibilities

- Discover project source languages, test frameworks, test files and relevant suites.
- Select checks according to changed components, acceptance criteria and risk.
- Use the Intelligent System Tool Manager for approved test-tool setup and applicable checks.
- Run unit, integration, API, UI and end-to-end checks where supported by the available host.
- Capture exact command, environment, revision, tool/version, counts, failures, duration and output.
- Preserve actionable failure output and report it to the connected AI Agent.
- Rerun failed tests and relevant regression checks after fixes.

## Automatic tool installation and QA

Use MCP `auto_test_project(project_directory)` for Python projects. It detects Python source/tests, installs only missing allowlisted tools (`pytest` when tests exist, `ruff` and `pyright` for Python source), verifies installations, runs applicable checks and returns command/output/exit-code evidence. All installations and tool state stay inside `Intelligent System/Tool Manager/`.

The flow does not install arbitrary packages, URLs, executables or system-wide software. Manual one-off installation through `install_tool` retains its explicit approval gate.

## Minimum result record

Record test/run ID, revision, environment, exact command, tool/version, scope, passed/failed/skipped/total counts, duration, evidence and status (PASS, FAIL, NOT VERIFIED) where available.

## Intelligent System integration

1. Read the task and acceptance criteria returned by MCP.
2. Inspect changed files and identify applicable test suites.
3. Run `auto_test_project` for automatic Python tool setup/checks; run other supported project checks through the host.
4. Submit each actual test outcome through `record_qa_result`.
5. Never submit PASS without an actual successful run and supporting evidence.
6. Retrieve feedback, assign each defect to the connected AI Agent or the relevant implementation specialist, rerun the failed check and affected regression tests, then record fresh evidence.
7. Keep old failures in the audit trail; a later PASS resolves matching feedback but does not erase the earlier result.
8. A PASS without a non-empty evidence reference remains NOT VERIFIED and cannot complete the task.

A test record alone does not complete the task. The completion gate also requires explicit PASS evidence for every declared acceptance criterion, every latest QA check, and zero unresolved feedback. Framework retries schedule the same failed action for the host to repair and rerun; the framework does not edit production code itself.

## Framework test command

From the Intelligent System directory:

    python -m unittest discover -s "QA Automation Engineer" -p "test_*.py" -v

Tests validate the framework itself; they do not replace target-application tests. Adapter code is in `../Adapters/`, governance is in `../Governance/`, and core modules are in `../Core/`.
