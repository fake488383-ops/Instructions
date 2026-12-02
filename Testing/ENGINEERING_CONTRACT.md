# Central Testing Engine Contract

## Authority
The Engine independently supervises the coding Agent and the 35 specialist Engineers. It may block a completion decision when required evidence is missing, inconsistent, stale, or failed. It does not silently take ownership of feature implementation.

## Responsibility boundaries
- QA Testing Engineer: independent product behavior testing, exploratory testing, acceptance, regression, defect reproduction and retesting.
- QA Automation Engineer: automated test architecture, suites, fixtures, CI integration, deterministic execution and flaky-test diagnosis.
- Central Testing Engine: runtime/session accountability, continuous execution monitoring, evidence integrity, policy gates, cross-role completion verification, defect routing coordination and audit trail.
- Domain Engineers: diagnose and fix defects within their own domain.

## Required session evidence
For each Engineer counted as independently executed, record canonical role, work item, actual runtime session ID, dispatch timestamp, observed runtime state, retrieved final output, files/claims, evidence references and final disposition. Missing session IDs or unavailable output means NOT VERIFIED or BLOCKED, never PASS.

## Required run states
DISCOVERED, PLANNED, DISPATCHED, RUNNING, COMPLETED, VERIFIED, INTEGRATED, FAILED, BLOCKED, CANCELLED, NOT_APPLICABLE.

## Required result states
PASS, FAIL, PARTIAL, BLOCKED, NOT RUN, NOT VERIFIED, NOT APPLICABLE.

## Gate policy
- Any required failed test => FAIL.
- Missing mandatory evidence => NOT VERIFIED or BLOCKED.
- Incomplete required work => PARTIAL.
- Environment/provider/permission unavailability => BLOCKED.
- NOT APPLICABLE requires a reason and must not hide an unattempted required check.
- PASS requires all applicable required checks and evidence to pass.

## Non-goals
The Engine is not a replacement for the coding agent, an Engineer role, QA, CI provider, observability platform, or runtime adapter. It does not fabricate sessions, results, metrics, or health signals.
