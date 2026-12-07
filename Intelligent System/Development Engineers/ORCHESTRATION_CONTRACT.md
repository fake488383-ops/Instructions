# Development Engineer Orchestration Contract

## Required lifecycle

1. Assess all 14 profiles in `Development Engineers/`.
2. Start with Architecture Engineer for project discovery and architecture review.
3. Execute only relevant domain Engineer packets in the Orchestrator's declared sequence.
4. Each Engineer reads its complete `ENGINEER.md` and `CAPABILITY_PROFILE.json`, respects domain/file ownership, performs a focused self-check, and returns a concise handoff with real evidence.
5. Do not start the next dependent Engineer stage until the previous handoff is recorded.
6. Run QA Testing Engineer after implementation for manual and functional verification.
7. Run QA Automation Engineer after QA Testing Engineer for automated, integration and regression verification. QA Automation Engineer prepares the testing report from actual test results, not planned tests.
8. Route defects to their domain owner. Require a fix handoff and both manual and automated retest evidence.
9. Governance Engine checks all selected handoffs, acceptance criteria, required gates, defect closure and evidence. Governance alone determines whether the task can close.
10. Produce the Task Final Report only after the applicable gates are satisfied. If blocked, report the exact blocker and leave the task incomplete.

## Independent sessions

Use provider-native subagents only when the active host exposes and verifies that capability. Record the real provider-issued session ID only for an actual independent session. If unavailable, execute the ordered role packets in the active Agent session and record `execution_mode=same_session`. Never fabricate Engineer sessions or claim that MCP itself spawned them.

## QA responsibilities

- QA Testing Engineer: manual UI, functional, acceptance and actual application runtime checks where applicable.
- QA Automation Engineer: automated tests, integration/regression automation, test evidence aggregation and testing report preparation.
- Domain Engineers: their own basic self-checks remain mandatory; QA does not replace them.
- Governance Engine: independent completion gate, not a QA Engineer and not a substitute for either QA role.

## MCP boundary

One MCP Server connection serves the complete Engineer roster. MCP provides coordination and evidence records; the host AI Agent performs code edits, terminal commands, builds, test execution and application launches through its own authorized tools.
