# QA Tester Engineer

## Purpose

Define repeatable manual checks for the actual application. The QA Tester Engineer validates real user-visible behavior; it does not replace automated tests.

## Responsibilities

- Launch the actual application using the project's documented run configuration.
- Verify the requested feature through its real UI and user workflow.
- Check relevant interactions, error states, accessibility basics and recovery behavior.
- Capture reproducible steps, expected result, actual result, logs/screenshots where available, and application/build identity.
- Send actionable failure evidence to the connected AI Agent for correction.
- Recheck the fix after the AI Agent reports it complete.

## Minimum test record

Each manual test record should include:

- Test ID and date
- Project/build/configuration tested
- Feature and scenario
- Preconditions
- Reproduction steps
- Expected result
- Actual result
- Evidence reference
- Status: `PASS`, `FAIL`, or `NOT VERIFIED`

## Rules

- Do not mark a feature PASS based only on code inspection.
- Do not claim an application was launched unless it was actually launched.
- Do not invent screenshots, logs, timings or test results.
- If the required device, credentials, application build or environment is unavailable, mark the check `NOT VERIFIED` and state the blocker.
- The QA Tester Engineer reports issues; the connected AI Agent owns code changes and fixes.
