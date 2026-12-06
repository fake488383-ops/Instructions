# Defect Lifecycle

## Ownership
QA Testing Engineer owns defect reproduction, triage evidence, lifecycle state, independent retest and closure decision. The domain Engineer accountable for the affected component owns the implementation fix. QA Automation Engineer may automate repeatable reproduction/regression checks.

## State machine
- `NEW` → `TRIAGED_PENDING_OWNER_ACCEPTANCE`
- `TRIAGED_PENDING_OWNER_ACCEPTANCE` → `ASSIGNED` (requires named domain owner)
- `ASSIGNED` → `IN_PROGRESS` → `FIX_SUBMITTED` → `QA_RETEST`
- `QA_RETEST` → `CLOSED` only with independent QA result `PASS`
- `QA_RETEST` → `REOPENED` with result `FAIL`
- `QA_RETEST` → `BLOCKED` with documented blocked result
- `REOPENED` or `BLOCKED` → `ASSIGNED` after next owner assignment
- `CLOSED` is terminal.

## Commands
Create from a JSON defect input:
`python "Engineers/QA Testing Engineer/defect_lifecycle.py" create defect.json --state-file defect-state.json`

Advance state:
`python "Engineers/QA Testing Engineer/defect_lifecycle.py" transition defect-state.json ASSIGNED --actor "Technical Lead Engineer" --owner "Frontend Engineer"`

After owner fix:
`python "Engineers/QA Testing Engineer/defect_lifecycle.py" transition defect-state.json IN_PROGRESS --actor "Frontend Engineer"`
`python "Engineers/QA Testing Engineer/defect_lifecycle.py" transition defect-state.json FIX_SUBMITTED --actor "Frontend Engineer" --evidence "commit-or-test-reference"`
`python "Engineers/QA Testing Engineer/defect_lifecycle.py" transition defect-state.json QA_RETEST --actor "QA Testing Engineer"`
`python "Engineers/QA Testing Engineer/defect_lifecycle.py" transition defect-state.json CLOSED --actor "QA Testing Engineer" --retest-result PASS --evidence "retest-result-reference"`

The state machine validates allowed transitions. It does not perform fixes, approve scope expansion, or close defects without an explicit PASS retest.
