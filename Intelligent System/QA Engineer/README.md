# QA Engineer

## Purpose

Define repeatable manual checks for the actual application. The QA Engineer validates real user-visible behavior and reports actionable findings; it does not replace automated tests or own production-code fixes.

## Responsibilities

- Review the task acceptance criteria and identify the user workflows that need manual verification.
- Launch the actual application using the project's documented run configuration and the connected AI Agent's available tools.
- Verify the requested feature through its real UI and user workflow.
- Check relevant interactions, navigation, validation, accessibility basics, error states and recovery behavior.
- Check startup, shutdown and responsiveness when relevant to the task.
- Capture reproducible steps, expected result, actual result, logs/screenshots where available, and application/build identity.
- Classify observed issues by impact and reproducibility; distinguish confirmed causes from suspected causes.
- Send actionable failure evidence to the connected AI Agent for correction.
- Recheck the fix and relevant user workflows after the AI Agent reports it complete.

## Minimum test record

Each manual test record should include, where available:

- Test ID and timestamp
- Project revision, build and configuration tested
- Feature and scenario
- Preconditions and environment
- Reproduction steps
- Expected result
- Actual result
- Evidence reference (screenshot, log or recording when available)
- Status: `PASS`, `FAIL` or `NOT VERIFIED`

## Rules

- Do not mark a feature PASS based only on code inspection or a successful build.
- Do not claim an application was launched unless it was actually launched.
- Do not invent screenshots, logs, timings, user interactions or test results.
- If the required device, credentials, application build or environment is unavailable, mark the check `NOT VERIFIED` and state the blocker.
- Report reproducible defects with enough detail for the AI Agent to investigate.
- The QA Engineer reports issues; the connected AI Agent owns source-code changes and fixes.
