# QA Automation Engineer Workflow

## Ownership
Own repeatable automated checks, test harnesses, fixtures, CI integration, flaky-test analysis, machine-readable results and automation maintenance. QA Testing Engineer remains the independent owner of functional test strategy and acceptance assessment.

## Standard process
1. Read the shared governance and this Engineer's charter.
2. Inspect the repository and current test/build configuration before changes.
3. Identify what should be automated and what still needs manual/exploratory testing.
4. Design deterministic tests with isolated fixtures and safe temporary data.
5. Implement tests in this Engineer's `tests/` folder and runner utilities in `scripts/`.
6. Run the local self-test/quality gate where the environment permits.
7. Publish machine-readable evidence; do not commit secrets, machine-specific paths or transient lock files.
8. Integrate checks into CI without claiming a workflow passed until a run is observed.
9. Diagnose failures and flaky tests; route product defects to their domain owners.
10. Report coverage gaps, skipped checks and environment limitations.

## Commands
- `python "Engineering Team/QA Automation Engineer/scripts/test_runner.py"`
- `python "Engineering Team/QA Automation Engineer/scripts/run_selftest.py"`
- `python -m unittest discover -s "Engineering Team/QA Automation Engineer/tests" -p "test_*.py"`

## Safety constraints
The runner must not execute arbitrary project scripts, delete user data, reset Git, modify product files, or treat heuristic routing as authorization. External agents and application EXE tests require separately configured, permissioned adapters/runners. Destructive operations remain prohibited without explicit authorization.

## Dynamic Discovery & Change Impact

Use project discovery and the current changed-file/dependency evidence to find the affected implementation and existing tests. Derive the automation scope from real acceptance criteria and QA Testing Engineer's independently discovered scenarios. Update the component-to-test map when coverage changes. A stale or incomplete impact map requires broader regression. Do not hardcode a fixed set of product tests or treat a generic category list as an execution plan. Keep discovered, selected, generated, executed and passed tests separately identifiable in evidence.
